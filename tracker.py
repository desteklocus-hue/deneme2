"""KO_Tracker - tek dosyalik masaustu uygulamasi.

Gerekli paketler: PySide6, websocket-client
Calistirma: python KO_Tracker.py
Chrome uzaktan hata ayiklama: 9222 portu acik olmali.
"""
import hmac
import os
import struct
import zlib
from urllib.parse import parse_qs
from datetime import datetime
import json
import time
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional
from collections import deque
from time import time as unix_time
import base64
import threading
import urllib.request
import websocket
from PySide6.QtCore import QThread, Signal
import uuid
from PySide6.QtCore import QObject, Signal, QTimer
from PySide6.QtNetwork import QHostAddress, QTcpServer, QTcpSocket
from PySide6.QtWebSockets import QWebSocketServer
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QFrame, QStackedWidget,
    QTableWidget, QTableWidgetItem, QHeaderView, QCheckBox
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor
import sys
from PySide6.QtWidgets import QApplication


# --- protocol/compression.py ---
def lzf_decompress(data, expected_size):
    out = bytearray(expected_size)
    ip = op = 0

    while ip < len(data):
        ctrl = data[ip]
        ip += 1

        if ctrl < 32:
            run = ctrl + 1
            if ip + run > len(data) or op + run > expected_size:
                raise ValueError("LZF duz kopya hatasi")
            out[op:op + run] = data[ip:ip + run]
            op += run
            ip += run
        else:
            length = ctrl >> 5
            ref = op - ((ctrl & 31) << 8) - 1

            if ip >= len(data):
                raise ValueError("LZF referans verisi eksik")

            if length == 7:
                length += data[ip]
                ip += 1
                if ip >= len(data):
                    raise ValueError("LZF uzatilmis referans verisi eksik")

            ref -= data[ip]
            ip += 1

            if ref < 0 or op + length + 2 > expected_size:
                raise ValueError("LZF geri referans hatasi")

            for _ in range(length + 2):
                out[op] = out[ref]
                op += 1
                ref += 1

    if op != expected_size:
        raise ValueError(f"LZF boyut hatasi: {op}/{expected_size}")

    return bytes(out)

# --- protocol/crypt.py ---
def crypt(data, key_bytes):
    size = len(data)
    lkey = (size * 157) & 255
    rkey = 2157
    out = bytearray(size)

    for i, value in enumerate(data):
        rsk = (rkey >> 8) & 255
        out[i] = value ^ rsk ^ key_bytes[i % 8] ^ lkey
        rkey = (rkey * 2171) & 0xFFFFFFFF

    return bytes(out)


def build_outgoing_frame(payload, packet_counter, transport_header, key_bytes):
    if len(transport_header) != 9:
        raise ValueError("Dis baslik 9 bayt olmali")

    if key_bytes is None or len(key_bytes) != 8:
        raise ValueError("Oturum sifreleme anahtari hazir degil")

    plain = struct.pack("<I", packet_counter & 0xFFFFFFFF) + bytes(payload)
    crc = (zlib.crc32(plain) ^ 0xFFFFFFFF) & 0xFFFFFFFF
    plain += struct.pack("<I", crc)

    encrypted = crypt(plain, key_bytes)
    if len(encrypted) > 65535:
        raise ValueError("Paket cok buyuk")

    return (
        bytes(transport_header)
        + b"\xAA\x55"
        + struct.pack("<H", len(encrypted))
        + encrypted
        + b"\x55\xAA"
    )


def verify_outgoing_frame(frame, key_bytes):
    """Oyunun kendi gonderdigi bir cerceveyi cozup birebir yeniden uretir.

    Basarisizsa build_outgoing_frame() gercek protokolle uyusmuyor demektir
    (CRC, sifreleme veya dis baslik) ve sunucu enjekte paketleri yok sayar.
    Donus: (basarili_mi, aciklama)
    """
    try:
        start = frame.find(b"\xAA\x55")
        if start != 9:
            return False, f"dis baslik 9 bayt degil (AA55 konumu={start})"

        frames = extract_frames(frame)
        if not frames:
            return False, "cerceve ayrisamadi"

        body = frames[0]
        plain = crypt(body, key_bytes)
        if len(plain) < 9:
            return False, f"cozulen veri cok kisa ({len(plain)} bayt)"

        counter = struct.unpack_from("<I", plain, 0)[0]
        payload = plain[4:-4]
        crc_in = struct.unpack_from("<I", plain, len(plain) - 4)[0]
        crc_calc = (zlib.crc32(plain[:-4]) ^ 0xFFFFFFFF) & 0xFFFFFFFF
        if crc_in != crc_calc:
            return False, (
                f"CRC uyusmuyor: pakette={crc_in:08x} hesaplanan={crc_calc:08x}"
            )

        original = frame[:start + 4 + len(body) + 2]
        rebuilt = build_outgoing_frame(payload, counter, frame[:9], key_bytes)
        if rebuilt != original:
            return False, "yeniden uretilen cerceve orijinalle ayni degil"

        return True, f"CRC ve yeniden uretim dogru | sayac={counter} | opcode={payload[0] if payload else '-'}"
    except Exception as exc:
        return False, f"{type(exc).__name__}: {exc}"


# --- protocol/framing.py ---
def extract_frames(data):
    frames = []
    pos = 0

    while True:
        start = data.find(b"\xAA\x55", pos)
        if start < 0 or start + 6 > len(data):
            break

        size = struct.unpack_from("<H", data, start + 2)[0]
        end = start + 4 + size + 2

        if end > len(data):
            pos = start + 2
            continue

        if data[end - 2:end] == b"\x55\xAA":
            frames.append(data[start + 4:end - 2])
            pos = end
        else:
            pos = start + 2

    return frames

# --- core/character.py ---
def parse_myinfo(payload):
    """WIZ_MYINFO (opcode 14) karakter bilgilerini cozer."""
    if not payload or payload[0] != 14:
        return None

    def need(pos, size):
        if pos < 0 or pos + size > len(payload):
            raise ValueError(
                f"MYINFO veri eksik: konum={pos}, boyut={size}, "
                f"paket={len(payload)}"
            )

    def u8(pos):
        need(pos, 1)
        return payload[pos]

    def u16(pos):
        need(pos, 2)
        return struct.unpack_from("<H", payload, pos)[0]

    def i16(pos):
        need(pos, 2)
        return struct.unpack_from("<h", payload, pos)[0]

    def u32(pos):
        need(pos, 4)
        return struct.unpack_from("<I", payload, pos)[0]

    def read_text(pos, size):
        need(pos, size)
        raw = payload[pos:pos + size]
        return raw.decode("utf-8", errors="replace")

    char_id = i16(1)
    name_len = u8(3)
    name = read_text(4, name_len)

    p = 4 + name_len
    x = u16(p) / 10.0
    z = u16(p + 2) / 10.0
    y = i16(p + 4) / 10.0

    nation = u8(p + 6)
    race = u8(p + 7)
    char_class = i16(p + 8)
    level = u8(p + 14)

    max_exp = u32(p + 17)
    exp = u32(p + 21)

    clan_name_len = u8(p + 40)
    clan_name = read_text(p + 41, clan_name_len)

    q = p + 41 + clan_name_len

    max_hp = i16(q + 6)
    hp = i16(q + 8)
    max_mp = i16(q + 10)
    mp = i16(q + 12)
    gold = u32(q + 34)

    return {
        "id": char_id,
        "name": name,
        "level": level,
        "hp": hp,
        "max_hp": max_hp,
        "mp": mp,
        "max_mp": max_mp,
        "exp": exp,
        "max_exp": max_exp,
        "gold": gold,
        "x": x,
        "y": y,
        "z": z,
        "nation": nation,
        "race": race,
        "class": char_class,
        "clan": clan_name,
    }

# --- core/combat.py ---
class CombatTracker:
    def __init__(self):
        self.events = []

    def add_magic_process(
        self,
        subtype,
        skill_id=None,
        character_id=None,
        target_id=None,
        details=None,
        direction="GIDEN",
    ):
        event = {
            "time": datetime.now().isoformat(timespec="milliseconds"),
            "type": "magic_process",
            "direction": direction,
            "subtype": subtype,
            "skill_id": skill_id,
            "character_id": character_id,
            "target_id": target_id,
            "details": details or {},
        }
        self.events.append(event)
        return event

    def add_damage(self, target_id, damage, remaining_hp=None):
        event = {
            "time": datetime.now().isoformat(timespec="milliseconds"),
            "type": "damage",
            "target_id": target_id,
            "damage": damage,
            "remaining_hp": remaining_hp,
        }
        self.events.append(event)
        return event

    def get_summary(self, target_id=None):
        events = self.get_history(target_id)

        damages = [
            event for event in events
            if event.get("type") == "damage"
        ]

        return {
            "total_damage": sum(
                event.get("damage", 0) for event in damages
            ),
            "hit_count": len(damages),
            "last_events": events[-20:],
        }

    def get_history(self, target_id=None):
        if target_id is None:
            return list(self.events)

        return [
            event for event in self.events
            if event.get("target_id") == target_id
        ]

# --- core/movement.py ---
class MovementTracker:
    def __init__(self):
        self.position = None
        self.history = []

    def update(self, x, y, z, entity_id=None, speed=None):
        previous = self.position

        current = {
            "entity_id": entity_id,
            "x": float(x),
            "y": float(y),
            "z": float(z),
            "speed": speed,
            "time": datetime.now().isoformat(timespec="milliseconds"),
        }

        self.position = current
        self.history.append({
            "previous": previous.copy() if previous else None,
            "current": current.copy(),
        })

        return current

    def get_position(self):
        return self.position

    def get_history(self):
        return list(self.history)

# --- core/skills.py ---
class SkillDatabase:
    def __init__(self, path=None):
        self.path = Path(path) if path else (
            Path(__file__).resolve().parent / "data" / "skills.json"
        )

        with self.path.open("r", encoding="utf-8") as f:
            self.data = json.load(f)

        self.main = self.data.get("main", {})
        self.tables = {
            key: self.data.get(key, {})
            for key in ("t1", "t2", "t3", "t4", "t6", "t7", "t9")
        }

    def get_skill(self, skill_id):
        key = str(int(skill_id))
        entry = self.main.get(key)

        if entry is None:
            return None

        result = dict(entry)
        result["skill_id"] = int(skill_id)

        for table_name, table in self.tables.items():
            result[table_name] = table.get(key, {})

        return result

    def cast_seconds(self, skill_id):
        skill = self.get_skill(skill_id)
        if not skill:
            return 0.0
        return int(skill.get("cast_time", 0)) / 10.0

    def cooldown_seconds(self, skill_id, party_heal_over_time=False):
        skill = self.get_skill(skill_id)
        if not skill:
            return 0.0

        recast = int(skill.get("cooldown", 0)) / 10.0

        if party_heal_over_time:
            duration = float(skill.get("t3", {}).get("duration", 0))
            return max(recast, duration)

        return recast

# --- core/skills.py ---
class SkillTiming:
    SKILL_TYPE_INTERVAL = 0.7
    INSTANT_HEAL_INTERVAL = 0.1

    def __init__(self, database):
        self.database = database
        self.cooldowns = {}
        self.type_gates = {}

    def remaining_cooldown(self, skill_id):
        now = time.monotonic()
        return max(0.0, self.cooldowns.get(int(skill_id), 0.0) - now)

    def can_use(self, skill_id, instant_heal=False):
        skill = self.database.get_skill(skill_id)
        if not skill:
            return False, "Skill bulunamadi"

        if self.remaining_cooldown(skill_id) > 0:
            return False, "Skill cooldown devam ediyor"

        now = time.monotonic()
        types = {
            int(skill.get("type1", 0)),
            int(skill.get("type2", 0)),
        }

        for slot in types:
            if 1 <= slot <= 7:
                remaining = self.type_gates.get(slot, 0.0) - now
                if remaining > 0:
                    return False, "Skill turu bekleme suresi devam ediyor"

        if instant_heal:
            remaining = self.type_gates.get(0, 0.0) - now
            if remaining > 0:
                return False, "Anlik iyilestirme bekleme suresi devam ediyor"

        return True, "Kullanilabilir"

    def record_use(self, skill_id, instant_heal=False,
                   party_heal_over_time=False):
        skill = self.database.get_skill(skill_id)
        if not skill:
            return False

        now = time.monotonic()
        cooldown = self.database.cooldown_seconds(
            skill_id,
            party_heal_over_time=party_heal_over_time
        )

        if cooldown > 0:
            self.cooldowns[int(skill_id)] = now + cooldown

        interval = (
            self.INSTANT_HEAL_INTERVAL
            if instant_heal else self.SKILL_TYPE_INTERVAL
        )

        types = {
            int(skill.get("type1", 0)),
            int(skill.get("type2", 0)),
        }

        for slot in types:
            if 1 <= slot <= 7:
                self.type_gates[slot] = now + interval

        if instant_heal:
            self.type_gates[0] = now + interval

        return True

# --- core/state.py ---
class GameState:
    character: Optional[dict] = None
    target: Optional[dict] = None
    attacks: list = field(default_factory=list)
    movements: list = field(default_factory=list)
    packet_count: int = 0

    def update_character(self, data: dict) -> None:
        if data:
            self.character = data.copy()

    def update_target(self, target_id: int, hp=None, max_hp=None) -> None:
        if self.target is None or self.target.get("id") != target_id:
            self.target = {
                "id": target_id,
                "hp": hp,
                "max_hp": max_hp,
            }
        else:
            if hp is not None:
                self.target["hp"] = hp
            if max_hp is not None:
                self.target["max_hp"] = max_hp

    def add_attack(self, event: dict) -> None:
        self.attacks.append(event)

    def add_movement(self, event: dict) -> None:
        self.movements.append(event)

# --- core/target.py ---
class TargetTracker:
    def __init__(self):
        self.current = None
        self.history = []

    def select(self, target_id, hp=None, max_hp=None):
        self.current = {
            "id": target_id,
            "hp": hp,
            "max_hp": max_hp,
            "last_hp": hp,
            "damage": 0,
        }
        self.history.append({
            "event": "select",
            "target_id": target_id,
            "hp": hp,
        })
        return self.current

    def update_hp(self, target_id, hp, max_hp=None):
        if self.current is None or self.current["id"] != target_id:
            self.select(target_id, hp, max_hp)
            return None

        previous_hp = self.current["hp"]
        damage = None

        if previous_hp is not None and hp < previous_hp:
            damage = previous_hp - hp
            self.current["damage"] += damage

        self.current["last_hp"] = previous_hp
        self.current["hp"] = hp

        if max_hp is not None:
            self.current["max_hp"] = max_hp

        self.history.append({
            "event": "hp_update",
            "target_id": target_id,
            "previous_hp": previous_hp,
            "hp": hp,
            "damage": damage,
        })
        return damage

# --- core/auto_loot.py ---
class AutoLootManager:
    """Sandik, esya, aktif islem ve zaman asimi takibi."""

    SUCCESS_RESULTS = (1, 2, 5)
    PARTY_RESULTS = (3, 4)
    ACTION_TIMEOUT = 8.0
    MAX_ATTEMPTS = 3
    MAX_ITEM_ATTEMPTS = 3

    def __init__(self):
        self.enabled = False
        self.bundles = {}
        self.queue = deque()
        self.events_seen = 0
        self.active_bundle_id = None
        self.pending_action = None
        self.pending_since = 0.0
        self.action_attempts = 0

    def set_enabled(self, enabled):
        self.enabled = bool(enabled)
        if not self.enabled:
            self.queue.clear()
            self.active_bundle_id = None
            self.pending_action = None
            self.pending_since = 0.0

    def process_events(self, events):
        if not self.enabled:
            return

        for event in events:
            if not isinstance(event, dict):
                continue

            self.events_seen += 1
            kind = event.get("type")

            if kind == "loot_drop":
                self._drop(event)
            elif kind == "bundle_open_request":
                self._opening(event)
            elif kind == "bundle_contents":
                self._contents(event)
            elif kind == "item_get_request":
                self._item_request(event)
            elif kind == "item_get_result":
                self._item_result(event)

        self._expire_pending()
        self._sync_queue()
        self._select_active()

    def _drop(self, event):
        bundle_id = int(event.get("bundle_id", 0))
        if not bundle_id:
            return

        if bundle_id not in self.bundles:
            self.bundles[bundle_id] = {
                "bundle_id": bundle_id,
                "mob_id": event.get("mob_id"),
                "state": "dropped",
                "items": {},
                "created_at": unix_time(),
                "attempts": 0,
            }
            self.queue.append(bundle_id)

    def _opening(self, event):
        bundle_id = int(event.get("bundle_id", 0))
        bundle = self.bundles.get(bundle_id)
        if bundle:
            bundle["state"] = "opening"
            # Sunucu cevabi gelene kadar islem beklemede kalmali.

    def _contents(self, event):
        bundle_id = int(event.get("bundle_id", 0))
        bundle = self.bundles.get(bundle_id)
        if not bundle:
            return

        if self.pending_action and self.pending_action.get("bundle_id") == bundle_id:
            self._clear_pending()

        if int(event.get("result", 0)) not in (0, 1):
            bundle["state"] = "open_failed"
            return

        items = {}
        for index, slot in enumerate(event.get("slots", [])):
            if not isinstance(slot, dict):
                continue

            item_id = int(slot.get("item_id", 0))
            slot_id = int(slot.get("slot", index))
            amount = int(slot.get("amount", 0))

            if item_id:
                items[slot_id] = {
                    "item_id": item_id,
                    "slot": slot_id,
                    "amount": amount,
                    "state": "available",
                    "attempts": 0,
                    "data": slot,
                }

        bundle["items"] = items
        bundle["state"] = "empty" if not items else "ready"

    def _item_request(self, event):
        bundle_id = int(event.get("bundle_id", 0))
        item_id = int(event.get("item_id", 0))
        bundle = self.bundles.get(bundle_id)
        if not bundle:
            return

        pending_slot = None
        if self.pending_action:
            if (self.pending_action.get("type") == "get_item"
                    and self.pending_action.get("bundle_id") == bundle_id
                    and self.pending_action.get("item_id") == item_id):
                pending_slot = self.pending_action.get("slot")

        if pending_slot is not None:
            item = bundle["items"].get(int(pending_slot))
            if item and item["item_id"] == item_id:
                item["state"] = "requested"
                return

        for item in bundle["items"].values():
            if item["item_id"] == item_id and item["state"] == "available":
                item["state"] = "requested"
                break
    def _item_result(self, event):
        item_id = int(event.get("item_id", 0))
        result = int(event.get("result", 0))

        bundle_id = int(event.get("bundle_id", 0))
        slot_id = event.get("slot")

        pending = self.pending_action
        if pending and pending.get("type") == "get_item":
            pending_item_id = int(pending.get("item_id", 0))

            if not bundle_id and pending_item_id == item_id:
                bundle_id = int(pending.get("bundle_id", 0))

            if slot_id is None and pending_item_id == item_id:
                slot_id = pending.get("slot")

        bundle = self.bundles.get(bundle_id)
        if not bundle:
            return

        items = bundle["items"]
        item = items.get(int(slot_id)) if slot_id is not None else None

        if item is None and item_id:
            item = next(
                (entry for entry in items.values()
                 if entry["item_id"] == item_id),
                None,
            )

        if item is None:
            return

        if pending and pending.get("bundle_id") == bundle_id:
            if pending.get("slot") == item["slot"]:
                self._clear_pending()

        if result in self.SUCCESS_RESULTS or result in self.PARTY_RESULTS:
            items.pop(item["slot"], None)
        else:
            # Ornegin envanter dolu: ayni esyayi sonsuza dek tekrar isteme.
            item["attempts"] = item.get("attempts", 0) + 1
            if item["attempts"] >= self.MAX_ITEM_ATTEMPTS:
                items.pop(item["slot"], None)
            else:
                item["state"] = "available"

        bundle["state"] = "completed" if not items else "ready"
    def _clear_pending(self):
        self.pending_action = None
        self.pending_since = 0.0
        self.action_attempts = 0

    def _expire_pending(self, now=None):
        if not self.pending_action:
            return

        now = unix_time() if now is None else now
        if now - self.pending_since < self.ACTION_TIMEOUT:
            return

        bundle_id = self.pending_action.get("bundle_id")
        bundle = self.bundles.get(bundle_id)

        if self.action_attempts >= self.MAX_ATTEMPTS:
            if bundle:
                if self.pending_action.get("type") == "open_bundle":
                    bundle["state"] = "open_failed"
                else:
                    slot_id = self.pending_action.get("slot")
                    item = bundle["items"].get(slot_id)
                    if item:
                        item["state"] = "available"
                    bundle["state"] = "stalled"
            self._clear_pending()
            return

        if bundle:
            if self.pending_action.get("type") == "open_bundle":
                bundle["state"] = "dropped"
            else:
                item = bundle["items"].get(self.pending_action.get("slot"))
                if item:
                    item["state"] = "available"
                bundle["state"] = "ready"

        self.pending_action = None
        self.pending_since = 0.0

    def _sync_queue(self):
        terminal = {"completed", "empty", "open_failed", "stalled"}
        self.queue = deque(
            bundle_id for bundle_id in self.queue
            if self.bundles.get(bundle_id, {}).get("state") not in terminal
        )

    def _select_active(self):
        if self.active_bundle_id in self.queue:
            return

        self.active_bundle_id = self.queue[0] if self.queue else None

    def next_action(self, now=None):
        """Sonraki islemi tarif eder; oyun istemcisine komut gondermez."""
        if not self.enabled:
            return None

        now = unix_time() if now is None else now
        self._expire_pending(now)
        self._sync_queue()
        self._select_active()

        if self.pending_action:
            return None

        if self.active_bundle_id is None:
            return None

        bundle = self.bundles[self.active_bundle_id]

        if bundle["state"] == "dropped":
            action = {
                "type": "open_bundle",
                "bundle_id": self.active_bundle_id,
            }
        elif bundle["state"] == "ready":
            item = next(
                (entry for entry in bundle["items"].values()
                 if entry["state"] == "available"),
                None,
            )
            if item is None:
                return None

            action = {
                "type": "get_item",
                "bundle_id": self.active_bundle_id,
                "item_id": item["item_id"],
                "slot": item["slot"],
            }
            item["state"] = "planned"
        else:
            return None

        self.pending_action = action
        self.pending_since = now
        self.action_attempts += 1
        bundle["attempts"] += 1
        return dict(action)

    def snapshot(self):
        return {
            "enabled": self.enabled,
            "queued": len(self.queue),
            "queue_order": list(self.queue),
            "active_bundle_id": self.active_bundle_id,
            "pending_action": self.pending_action,
            "action_attempts": self.action_attempts,
            "bundles": len(self.bundles),
            "events_seen": self.events_seen,
            "states": {
                bundle_id: {
                    "state": bundle["state"],
                    "item_count": len(bundle["items"]),
                }
                for bundle_id, bundle in self.bundles.items()
            },
        }

# --- analyzer/live.py ---
PRIVATE_KEY = 1311768467284833366

# --- analyzer/live.py ---
class LiveAnalyzer:
    def __init__(self):
        self.key_bytes = None
        self.public_key = None
        self.state = GameState()
        self.target_tracker = TargetTracker()
        self.combat_tracker = CombatTracker()
        self.character = {}
        self.errors = []

        skill_file = Path(__file__).resolve().parent / "data" / "skills.json"
        self.skills = {}
        if skill_file.exists():
            with skill_file.open("r", encoding="utf-8") as f:
                self.skills = json.load(f).get("main", {})

    def reset_session(self):
        """Yeni oyun baglantisi: eski sifreleme anahtari gecersizdir."""
        self.key_bytes = None
        self.public_key = None

    def process(self, item):
        result = {
            "character": None,
            "target": None,
            "events": [],
            "decoded_count": 0,
            "errors": [],
            "decoded_packets": [],
        }

        if "/tcp/" not in item.get("url", ""):
            return result

        direction = item.get("direction")
        if direction not in ("GELEN", "GIDEN"):
            return result

        try:
            raw = base64.b64decode(item.get("payload", ""))
            frames = extract_frames(raw)

            for body in frames:
                if direction == "GIDEN":
                    if self.key_bytes is None:
                        continue

                    decoded = crypt(body, self.key_bytes)
                    if len(decoded) < 9:
                        continue

                    payload = decoded[4:-4]
                else:
                    payload = body

                    if self.key_bytes is not None:
                        decrypted = crypt(body, self.key_bytes)

                        if decrypted.startswith(b"\xFC\x1E") and len(decrypted) >= 6:
                            payload = decrypted[5:]
                        elif len(body) >= 11 and body[0] == 43:
                            # Yeni baglantinin anahtar paketi duz gelir (opcode 43).
                            # Eski anahtarla cozulemedigi icin oturumu sifirla.
                            self.reset_session()
                            payload = body
                        else:
                            continue
                    elif body.startswith(b"\xFC\x1E") and len(body) >= 6:
                        payload = body[5:]

                if not payload:
                    continue

                self._dispatch(payload, result, direction=direction)
                result["decoded_count"] += 1

        except Exception as exc:
            result["errors"].append(str(exc))

        result["character"] = self.character.copy() or None
        result["target"] = (
            self.target_tracker.current.copy()
            if self.target_tracker.current else None
        )
        return result

    def _dispatch(self, payload, result, depth=0, direction=None):
        if not payload or depth > 8:
            return

        opcode = payload[0]

        result.setdefault("decoded_packets", []).append({
            "direction": direction,
            "opcode": opcode,
            "length": len(payload),
            "hex": payload.hex(" "),
        })

        if opcode == 43 and len(payload) >= 11:
            self.public_key = struct.unpack_from("<q", payload, 3)[0]
            value = (self.public_key ^ PRIVATE_KEY) & 0xFFFFFFFFFFFFFFFF
            self.key_bytes = value.to_bytes(8, "little")
            result["events"].append({"type": "key_received"})
            return

        if opcode == 66:
            if len(payload) < 9:
                return
            compressed_size, original_size = struct.unpack_from("<HH", payload, 1)
            compressed = payload[9:9 + compressed_size]
            inflated = lzf_decompress(compressed, original_size)
            self._dispatch(inflated, result, depth + 1, direction)
            return

        if opcode == 68:
            if len(payload) < 3:
                return
            total = int.from_bytes(payload[1:3], "little")
            pos = 3
            while pos < total:
                if pos + 2 > len(payload):
                    return
                size = int.from_bytes(payload[pos:pos + 2], "little")
                pos += 2
                if size <= 0 or size >= total or pos + size > len(payload):
                    return
                self._dispatch(payload[pos:pos + size], result, depth + 1, direction)
                pos += size
            return

        if opcode == 14:
            info = parse_myinfo(payload)
            if info:
                self.character.update(info)
                self.state.update_character(self.character)
                result["events"].append({"type": "myinfo"})
            return

        # Knight Online 1.298 loot paketleri; yon bilgisi zorunludur.
        if opcode == 0x23 and direction == "GELEN" and len(payload) >= 7:
            mob_id = struct.unpack_from("<h", payload, 1)[0]
            bundle_id = struct.unpack_from("<I", payload, 3)[0]
            result["events"].append({
                "type": "loot_drop",
                "mob_id": mob_id,
                "bundle_id": bundle_id,
            })
            return

        if opcode == 0x24 and direction == "GIDEN" and len(payload) >= 5:
            bundle_id = struct.unpack_from("<I", payload, 1)[0]
            result["events"].append({
                "type": "bundle_open_request",
                "bundle_id": bundle_id,
            })
            return

        if opcode == 0x24 and direction == "GELEN" and len(payload) >= 42:
            slots = []
            for index in range(6):
                offset = 1 + index * 6
                item_id, amount = struct.unpack_from("<Ih", payload, offset)
                if item_id or amount:
                    slots.append({
                        "slot": index,
                        "item_id": item_id,
                        "amount": amount,
                    })
            bundle_id = struct.unpack_from("<I", payload, 37)[0]
            status = payload[41]
            result["events"].append({
                "type": "bundle_contents",
                "bundle_id": bundle_id,
                "result": status,
                "slots": slots,
            })
            return

        if opcode == 0x26 and direction == "GIDEN" and len(payload) >= 9:
            bundle_id, item_id = struct.unpack_from("<II", payload, 1)
            result["events"].append({
                "type": "item_get_request",
                "bundle_id": bundle_id,
                "item_id": item_id,
            })
            return

        if opcode == 0x26 and direction == "GELEN" and len(payload) >= 2:
            status = payload[1]
            event = {"type": "item_get_result", "result": status}

            if status in (1, 2, 5):
                minimum = 15 if status == 2 else 17
                if len(payload) < minimum:
                    return
                event["slot"] = payload[2]
                event["item_id"] = struct.unpack_from("<I", payload, 3)[0]
                offset = 7
                if status != 2:
                    event["amount"] = struct.unpack_from("<h", payload, offset)[0]
                    offset += 2
                event["total_gold"] = struct.unpack_from("<I", payload, offset)[0]
                offset += 4
                event["bundle_id"] = struct.unpack_from("<I", payload, offset)[0]
            elif status in (0, 7) and len(payload) >= 10:
                event["item_id"] = struct.unpack_from("<I", payload, 2)[0]
                event["bundle_id"] = struct.unpack_from("<I", payload, 6)[0]
            elif status in (3, 4) and len(payload) >= 6:
                event["item_id"] = struct.unpack_from("<I", payload, 2)[0]

            result["events"].append(event)
            return


        if opcode == 34 and len(payload) >= 14:
            target_id = struct.unpack_from("<h", payload, 1)[0]
            maximum, current = struct.unpack_from("<ii", payload, 4)
            change = struct.unpack_from("<h", payload, 12)[0]

            damage = self.target_tracker.update_hp(
                target_id, current, maximum
            )
            self.state.update_target(target_id, current, maximum)

            if damage:
                self.combat_tracker.add_damage(
                    target_id, damage, current
                )

            result["events"].append({
                "type": "target_hp",
                "target_id": target_id,
                "hp": current,
                "max_hp": maximum,
                "change": change,
                "damage": damage,
            })
            return

        if opcode == 74 and len(payload) >= 10:
            change_type = payload[1]
            amount, total = struct.unpack_from("<II", payload, 2)
            self.character["gold"] = total
            self.state.update_character(self.character)
            result["events"].append({
                "type": "gold",
                "amount": amount,
                "total": total,
                "change_type": change_type,
            })
            return

        if opcode == 6 and len(payload) >= 12:
            mover_id = struct.unpack_from("<h", payload, 1)[0]
            if mover_id == self.character.get("id"):
                x = struct.unpack_from("<H", payload, 3)[0] / 10.0
                z = struct.unpack_from("<H", payload, 5)[0] / 10.0
                y = struct.unpack_from("<h", payload, 7)[0] / 10.0
                self.character.update({"x": x, "y": y, "z": z})
                self.state.update_character(self.character)
                result["events"].append({"type": "movement"})
            return

        if opcode == 49 and len(payload) >= 22:
            stage = payload[1]
            skill_id, source_id, target_id = struct.unpack_from("<Ihh", payload, 2)
            data = struct.unpack_from("<6h", payload, 10)

            skill = self.skills.get(str(skill_id), {})

            result["events"].append({
                "type": "magic_process",
                "stage": stage,
                "stage_name": {
                    1: "CASTING",
                    2: "FLYING",
                    3: "EFFECTING",
                    4: "FAIL",
                    6: "CANCEL",
                    7: "CANCEL_TRANSFORMATION",
                    10: "FAIL_TRANSFORMATION",
                }.get(stage, "UNKNOWN"),
                "skill_id": skill_id,
                "skill_name": skill.get("name", "Bilinmeyen"),
                "source_id": source_id,
                "target_id": target_id,
                "data": list(data),
            })
            return

# --- capture/service.py ---
class CaptureService(QThread):
    packet_received = Signal(dict)
    status_changed = Signal(str)
    error_occurred = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.root = Path(__file__).resolve().parent
        self.log_path = self.root / "data" / "ko_game_packets.jsonl"

        self.stop_event = threading.Event()
        self.file_lock = threading.Lock()
        self.socket_lock = threading.Lock()
        self.sockets = []
        self.active_targets = set()
        self.active_lock = threading.Lock()

    def stop(self):
        self.stop_event.set()

        with self.socket_lock:
            active = list(self.sockets)

        for ws in active:
            try:
                ws.close()
            except Exception:
                pass


    def run(self):
        self.stop_event.clear()
        self.status_changed.emit("Myko ana sayfasi araniyor...")

        while not self.stop_event.is_set():
            ws = None

            try:
                with urllib.request.urlopen(
                    "http://127.0.0.1:9222/json/list",
                    timeout=5
                ) as response:
                    targets = json.loads(
                        response.read().decode("utf-8")
                    )

                pages = [
                    target for target in targets
                    if target.get("type") == "page"
                    and "play.mykoretro.com" in target.get("url", "")
                    and target.get("webSocketDebuggerUrl")
                ]

                if not pages:
                    self.status_changed.emit(
                        "Myko sayfasi bekleniyor..."
                    )
                    self.stop_event.wait(2)
                    continue

                page = pages[0]
                name = "PAGE " + page.get("url", "")

                ws = websocket.create_connection(
                    page["webSocketDebuggerUrl"],
                    timeout=5,
                    suppress_origin=True
                )
                ws.settimeout(1)

                with self.socket_lock:
                    self.sockets.append(ws)

                self.status_changed.emit(
                    "Ana sayfaya baglandi; Worker takibi baslatiliyor..."
                )

                next_id = 1
                cdp_pending = {}
                cdp_results = {}

                def send_command(method, params=None, session_id=None):
                    nonlocal next_id
                    command_id = next_id
                    command = {
                        "id": command_id,
                        "method": method,
                        "params": params or {}
                    }
                    if session_id:
                        command["sessionId"] = session_id

                    ws.send(json.dumps(command))
                    cdp_pending[command_id] = {
                        "method": method,
                        "session_id": session_id,
                        "sent_at": time.monotonic()
                    }
                    next_id += 1
                    return command_id

                def evaluate_js(expression, session_id=None):
                    command_id = send_command(
                        "Runtime.evaluate",
                        {
                            "expression": expression,
                            "returnByValue": True,
                            "awaitPromise": True
                        },
                        session_id
                    )
                    return command_id

                # --- __KO_WASM_EARLY_PROBE__: sayfa kodundan once WASM export indekslerini yakala ---
                wasm_probe_script = r"""
(() => {
    if (window.__KO_WASM_EARLY_PROBE_V2__) return;
    window.__KO_WASM_EARLY_PROBE_V2__ = true;

    const TARGETS = new Set([43550, 2316, 7421, 56560]);
    const moduleMaps = new WeakMap();
    const createdTables = [];
    const MAX_TABLE_SAMPLES = 48;

    function report(type, data) {
        try {
            if (typeof window.__koTrackerReport === "function") {
                window.__koTrackerReport(JSON.stringify({
                    type, time: new Date().toISOString(), ...data
                }));
            }
        } catch (_) {}
    }

    function safeKeys(value) {
        try { return value ? Reflect.ownKeys(value).map(String).slice(0, 100) : []; }
        catch (_) { return []; }
    }

    function koSnapshot(ko) {
        if (!ko || typeof ko !== "object") return null;
        const result = {};
        for (const key of safeKeys(ko)) {
            let value;
            try { value = ko[key]; } catch (_) { result[key] = {readError: true}; continue; }
            const item = {type: typeof value};
            if (value && (typeof value === "object" || typeof value === "function")) {
                item.keys = safeKeys(value);
                if (typeof value === "function") {
                    try { item.source = Function.prototype.toString.call(value).slice(0, 500); }
                    catch (_) {}
                }
            } else if (value === null || ["string", "number", "boolean"].includes(typeof value)) {
                item.value = value;
            }
            result[key] = item;
        }
        return result;
    }

    const hookedKoSockets = new WeakSet();
    let koSocketSendCount = 0;
    const MAX_KO_SOCKET_SEND_REPORTS = 100;

    function hookKoSocket(ko) {
        const socket = ko && ko.socket;
        if (!socket || typeof socket.send !== "function" || hookedKoSockets.has(socket)) return;
        const original = socket.send;
        const wrapped = function(id, text, ...rest) {
            const callId = ++koSocketSendCount;
            let stack = "";
            if (callId <= MAX_KO_SOCKET_SEND_REPORTS) {
                try { stack = String(new Error().stack || "").split("\n").slice(0, 14).join("\n"); } catch (_) {}
                report("ko_socket_send_call", {
                    callId,
                    socketId: id,
                    payloadType: typeof text,
                    payloadLength: typeof text === "string" ? text.length : null,
                    payloadPreview: typeof text === "string" ? text.slice(0, 120) : "",
                    extraArgs: rest.map(summarizeCallValue),
                    stack
                });
            } else if (callId === MAX_KO_SOCKET_SEND_REPORTS + 1) {
                report("ko_socket_send_limit", {limit: MAX_KO_SOCKET_SEND_REPORTS});
            }
            return Reflect.apply(original, this, [id, text, ...rest]);
        };
        try {
            Object.defineProperty(wrapped, "name", {value: original.name || "send"});
            socket.send = wrapped;
            if (socket.send === wrapped) {
                hookedKoSockets.add(socket);
                report("ko_socket_send_hook_installed", {socketKeys: safeKeys(socket)});
            } else {
                report("ko_socket_send_hook_failed", {error: "socket.send assignment did not stick"});
            }
        } catch (error) {
            report("ko_socket_send_hook_failed", {error: String(error)});
        }
    }

    function startKoPolling(ko) {
        if (!ko || window.__KO_WASM_KO_POLLING__) return;
        hookKoSocket(ko);
        window.__KO_WASM_KO_POLLING__ = true;
        let previous = "";
        let count = 0;
        const timer = setInterval(() => {
            count++;
            const snapshot = koSnapshot(ko);
            const serialized = JSON.stringify(snapshot);
            if (serialized !== previous) {
                previous = serialized;
                report("ko_runtime_snapshot", {poll: count, snapshot});
            }
            if (count >= 40) {
                clearInterval(timer);
                report("ko_runtime_poll_finished", {polls: count});
            }
        }, 750);
    }

    document.addEventListener("ko-hub", event => {
        const ko = event && event.detail;
        window.__KO_EARLY_HUB__ = ko;
        report("ko_hub", {
            koKeys: safeKeys(ko),
            socketKeys: safeKeys(ko && ko.socket)
        });
        hookKoSocket(ko);
        startKoPolling(ko);
    }, true);

    function readU32(bytes, state) {
        let value = 0, shift = 0, byte;
        do {
            if (state.p >= bytes.length || shift > 35) throw new Error("LEB128 invalid");
            byte = bytes[state.p++];
            value |= (byte & 0x7f) << shift;
            shift += 7;
        } while (byte & 0x80);
        return value >>> 0;
    }

    function readName(bytes, state) {
        const n = readU32(bytes, state);
        if (state.p + n > bytes.length) throw new Error("name out of bounds");
        const name = new TextDecoder().decode(bytes.subarray(state.p, state.p + n));
        state.p += n;
        return name;
    }

    function parseExportSection(source) {
        const bytes = source instanceof Uint8Array ? source : new Uint8Array(source);
        if (bytes.length < 8 || bytes[0] !== 0 || bytes[1] !== 0x61 ||
            bytes[2] !== 0x73 || bytes[3] !== 0x6d) return [];
        const state = {p: 8};
        while (state.p < bytes.length) {
            const sectionId = bytes[state.p++];
            const sectionSize = readU32(bytes, state);
            const end = state.p + sectionSize;
            if (end > bytes.length) throw new Error("section out of bounds");
            if (sectionId === 7) {
                const count = readU32(bytes, state);
                const exports = [];
                for (let i = 0; i < count; i++) {
                    const name = readName(bytes, state);
                    const kind = bytes[state.p++];
                    const index = readU32(bytes, state);
                    exports.push({name, kind, index});
                }
                return exports;
            }
            state.p = end;
        }
        return [];
    }

    function asBytes(source) {
        if (source instanceof ArrayBuffer) return new Uint8Array(source);
        if (ArrayBuffer.isView(source)) {
            return new Uint8Array(source.buffer, source.byteOffset, source.byteLength);
        }
        return null;
    }

    function tableSummary(table, origin) {
        let length = 0;
        try { length = table.length >>> 0; } catch (_) {}
        const indexes = [];
        const limit = Math.min(length, MAX_TABLE_SAMPLES);
        for (let i = 0; i < limit; i++) indexes.push(i);
        if (length > limit && length > 0) indexes.push(length - 1);
        // Tablo yuvasi indeksi ile WASM fonksiyon adi farkli olabilir.
        // Bu nedenle tum tabloyu tarayip cagri izindeki fonksiyon adlarini eslestir.
        for (const target of TARGETS) {
            if (Number.isInteger(target) && target >= 0 && target < length) {
                indexes.push(target);
            }
        }
        const uniqueIndexes = [...new Set(indexes)].sort((a, b) => a - b);
        const entries = [];
        const targetFunctionMatches = [];
        for (const index of uniqueIndexes) {
            try {
                const value = table.get(index);
                const name = typeof value === "function" ? (value.name || "") : "";
                entries.push({
                    index,
                    type: typeof value,
                    isNull: value === null,
                    name,
                    source: typeof value === "function"
                        ? Function.prototype.toString.call(value).slice(0, 180)
                        : undefined
                });
            } catch (error) {
                entries.push({index, error: String(error)});
            }
        }
        for (let index = 0; index < length; index++) {
            try {
                const value = table.get(index);
                if (typeof value === "function" && TARGETS.has(Number(value.name))) {
                    targetFunctionMatches.push({index, name: value.name});
                }
            } catch (_) {}
        }
        return {
            origin, length, sampled: entries.length, entries,
            targetFunctionMatches
        };
    }

    const TARGET_TABLE_INDEXES = new Set([2316, 7421, 43550, 56560]);
    function inspectInstance(result, source, exportMap, meta) {
        try {
            const instance = result && result.instance ? result.instance : result;
            const module = result && result.module ? result.module : null;
            const exportsObject = instance && instance.exports;
            const runtimeNames = exportsObject ? Object.keys(exportsObject) : [];
            let imports = [], moduleExports = [];
            if (module) {
                try { imports = WebAssembly.Module.imports(module); } catch (_) {}
                try { moduleExports = WebAssembly.Module.exports(module); } catch (_) {}
            }
            const mapped = exportMap || [];
            const targetMatches = mapped.filter(item => item.kind === 0 && TARGETS.has(item.index));
            const exportedTables = [];
            if (exportsObject) {
                for (const name of runtimeNames) {
                    const value = exportsObject[name];
                    if (typeof WebAssembly.Table === "function" && value instanceof WebAssembly.Table) {
                        const summary = tableSummary(value, "export:" + name);
                        summary.targetEntries = summary.entries.filter(entry => TARGET_TABLE_INDEXES.has(entry.index));
                        exportedTables.push(summary);
                    }
                }
            }
            report("wasm_instance_v2", {
                source,
                responseUrl: meta && meta.url || "",
                byteLength: meta && meta.byteLength || null,
                moduleImportCount: imports.length,
                moduleImports: imports,
                moduleExportCount: moduleExports.length,
                moduleExports,
                runtimeExportNames: runtimeNames,
                functionExportCount: mapped.filter(item => item.kind === 0).length,
                targetMatches,
                exports: mapped.map(item => ({
                    index: item.index,
                    name: item.name,
                    kind: item.kind,
                    runtimeType: typeof (exportsObject && exportsObject[item.name])
                })),
                exportedTables,
                createdTableCount: createdTables.length,
                createdTables: createdTables.slice(-12).map((table, i) => {
                    const summary = tableSummary(
                        table,
                        "created:" + (createdTables.length - Math.min(12, createdTables.length) + i)
                    );
                    summary.targetEntries = summary.entries.filter(entry => TARGET_TABLE_INDEXES.has(entry.index));
                    return summary;
                })
            });
        } catch (error) {
            report("wasm_probe_error_v2", {source, error: String(error)});
        }
    }

    // WebAssembly.Table örneklerini, oyun başlarken oluşturuldukları anda kaydet.
    try {
        const OriginalTable = WebAssembly.Table;
        WebAssembly.Table = new Proxy(OriginalTable, {
            construct(target, args, newTarget) {
                const table = Reflect.construct(target, args, newTarget);
                createdTables.push(table);
                report("wasm_table_created", {
                    count: createdTables.length,
                    descriptor: args && args[0] ? args[0] : null,
                    length: table.length
                });
                return table;
            }
        });
    } catch (error) {
        report("wasm_table_hook_error", {error: String(error)});
    }

    const wasm = WebAssembly;

    if (typeof wasm.instantiateStreaming === "function") {
        const original = wasm.instantiateStreaming;
        wasm.instantiateStreaming = function(source, imports) {
            const prepared = Promise.resolve(source).then(async response => {
                let map = [], byteLength = null;
                try {
                    const copy = await response.clone().arrayBuffer();
                    byteLength = copy.byteLength;
                    map = parseExportSection(copy);
                } catch (error) {
                    report("wasm_bytes_error_v2", {
                        source: "instantiateStreaming",
                        responseUrl: response && response.url || "",
                        error: String(error)
                    });
                }
                return {response, map, byteLength, url: response && response.url || ""};
            });
            return prepared.then(({response, map, byteLength, url}) =>
                original.call(this, response, imports).then(result => {
                    inspectInstance(result, "instantiateStreaming", map, {byteLength, url});
                    return result;
                })
            );
        };
    }

    if (typeof wasm.instantiate === "function") {
        const original = wasm.instantiate;
        wasm.instantiate = function(source, imports) {
            let map = [], byteLength = null;
            try {
                const bytes = asBytes(source);
                if (bytes) {
                    byteLength = bytes.byteLength;
                    map = parseExportSection(bytes);
                } else if (source instanceof wasm.Module) {
                    map = moduleMaps.get(source) || [];
                }
            } catch (error) {
                report("wasm_bytes_error_v2", {source: "instantiate", error: String(error)});
            }
            return original.call(this, source, imports).then(result => {
                inspectInstance(result, "instantiate", map, {byteLength, url: ""});
                return result;
            });
        };
    }

    if (typeof wasm.compile === "function") {
        const original = wasm.compile;
        wasm.compile = function(source) {
            let map = [], byteLength = null;
            try {
                const bytes = asBytes(source);
                if (bytes) {
                    byteLength = bytes.byteLength;
                    map = parseExportSection(bytes);
                }
            } catch (error) {
                report("wasm_bytes_error_v2", {source: "compile", error: String(error)});
            }
            return original.call(this, source).then(module => {
                moduleMaps.set(module, map);
                let imports = [], exports = [];
                try { imports = WebAssembly.Module.imports(module); } catch (_) {}
                try { exports = WebAssembly.Module.exports(module); } catch (_) {}
                report("wasm_compiled_v2", {
                    source: "compile", byteLength, moduleImports: imports,
                    moduleExports: exports, parsedExports: map.length,
                    targetMatches: map.filter(item => item.kind === 0 && TARGETS.has(item.index))
                });
                return module;
            });
        };
    }

    if (typeof wasm.compileStreaming === "function") {
        const original = wasm.compileStreaming;
        wasm.compileStreaming = function(source) {
            const prepared = Promise.resolve(source).then(async response => {
                let map = [], byteLength = null;
                try {
                    const copy = await response.clone().arrayBuffer();
                    byteLength = copy.byteLength;
                    map = parseExportSection(copy);
                } catch (error) {
                    report("wasm_bytes_error_v2", {
                        source: "compileStreaming",
                        responseUrl: response && response.url || "",
                        error: String(error)
                    });
                }
                return {response, map, byteLength, url: response && response.url || ""};
            });
            return prepared.then(({response, map, byteLength, url}) =>
                original.call(this, response).then(module => {
                    moduleMaps.set(module, map);
                    let imports = [], exports = [];
                    try { imports = WebAssembly.Module.imports(module); } catch (_) {}
                    try { exports = WebAssembly.Module.exports(module); } catch (_) {}
                    report("wasm_compiled_v2", {
                        source: "compileStreaming", responseUrl: url, byteLength,
                        moduleImports: imports, moduleExports: exports,
                        parsedExports: map.length,
                        targetMatches: map.filter(item => item.kind === 0 && TARGETS.has(item.index))
                    });
                    return module;
                })
            );
        };
    }

    report("probe_installed_v2", {
        instantiateStreaming: typeof wasm.instantiateStreaming,
        instantiate: typeof wasm.instantiate,
        compileStreaming: typeof wasm.compileStreaming,
        compile: typeof wasm.compile,
        tableHooked: WebAssembly.Table !== undefined
    });
})();
"""
                send_command("Runtime.enable")
                send_command("Runtime.addBinding", {"name": "__koTrackerReport"})
                send_command("Page.enable")
                send_command(
                    "Page.addScriptToEvaluateOnNewDocument",
                    {"source": wasm_probe_script}
                )
                self.status_changed.emit(
                    "WASM erken izleme kuruldu. Yakalama icin oyun sayfasini bir kez yenile."
                )

                send_command("Network.enable")
                send_command(
                    "Target.setAutoAttach",
                    {
                        "autoAttach": True,
                        "waitForDebuggerOnStart": False,
                        "flatten": True
                    }
                )

                session_names = {}
                session_sockets = {}
                enabled_sessions = set()
                attached_count = 0

                self.status_changed.emit(
                    "Worker otomatik takibi aktif."
                )

                while not self.stop_event.is_set():
                    try:
                        raw = ws.recv()
                        if not raw:
                            with (self.root / "capture_error.log").open("a", encoding="utf-8") as f:
                                f.write("\nWS_RECV_EMPTY: Chrome bos veri dondurdu\n")
                            break
                        message = json.loads(raw)

                    except websocket.WebSocketTimeoutException:
                        continue

                    except websocket.WebSocketConnectionClosedException as exc:
                        with (self.root / "capture_error.log").open("a", encoding="utf-8") as f:
                            f.write(f"\nWS_CONNECTION_CLOSED: {exc!r}\n")
                        break

                    method = message.get("method", "")
                    params = message.get("params", {})
                    session_id = message.get("sessionId")

                    if method == "Runtime.bindingCalled" and params.get("name") == "__koTrackerReport":
                        try:
                            probe_item = json.loads(params.get("payload", "{}"))
                            probe_path = self.root / "data" / "ko_wasm_probe.jsonl"
                            probe_path.parent.mkdir(parents=True, exist_ok=True)
                            with probe_path.open("a", encoding="utf-8") as probe_file:
                                probe_file.write(
                                    json.dumps(probe_item, ensure_ascii=False) + "\n"
                                )
                            if probe_item.get("type") == "wasm_instance":
                                matches = probe_item.get("targetMatches", [])
                                if matches:
                                    summary = ", ".join(
                                        f'{item.get("index")}={item.get("name")}'
                                        for item in matches
                                    )
                                    self.status_changed.emit(
                                        "WASM hedef fonksiyon export eslesmesi: " + summary
                                    )
                                else:
                                    self.status_changed.emit(
                                        "WASM yakalandi; hedef fonksiyonlar export tablosunda yok."
                                    )
                        except Exception as probe_exc:
                            with (self.root / "capture_error.log").open("a", encoding="utf-8") as error_file:
                                error_file.write(
                                    "\nWASM_PROBE_EVENT_ERROR: " + repr(probe_exc) + "\n"
                                )
                        continue

                    if method == "Target.attachedToTarget":
                        child_session = params.get("sessionId")
                        info = params.get("targetInfo", {})
                        target_type = info.get("type", "?")
                        target_url = info.get("url", "")
                        target_name = target_type + " " + target_url

                        if child_session:
                            session_names[child_session] = target_name
                            session_sockets[child_session] = {}

                            if child_session not in enabled_sessions:
                                send_command(
                                    "Network.enable",
                                    session_id=child_session
                                )
                                enabled_sessions.add(child_session)

                            attached_count += 1
                            self.status_changed.emit(
                                f"Worker baglandi ({attached_count}): "
                                f"{target_name}"
                            )

                        continue

                    if method == "Target.detachedFromTarget":
                        detached = params.get("sessionId")
                        session_names.pop(detached, None)
                        session_sockets.pop(detached, None)
                        enabled_sessions.discard(detached)
                        continue

                    if method == "Network.webSocketCreated":
                        request_id = params.get("requestId")
                        url = params.get("url", "")

                        if session_id:
                            sockets = session_sockets.setdefault(
                                session_id, {}
                            )
                        else:
                            sockets = session_sockets.setdefault(
                                "__page__", {}
                            )

                        sockets[request_id] = url
                        continue

                    if method not in (
                        "Network.webSocketFrameReceived",
                        "Network.webSocketFrameSent"
                    ):
                        continue

                    request_id = params.get("requestId")

                    if session_id:
                        sockets = session_sockets.get(session_id, {})
                        target_name = session_names.get(
                            session_id, "WORKER"
                        )
                    else:
                        sockets = session_sockets.setdefault(
                            "__page__", {}
                        )
                        target_name = name

                    url = sockets.get(request_id, "")

                    if "/tcp/" not in url:
                        continue

                    response_data = params.get("response", {})

                    item = {
                        "time": datetime.now().isoformat(),
                        "target": target_name,
                        "url": url,
                        "direction": (
                            "GELEN"
                            if method.endswith("Received")
                            else "GIDEN"
                        ),
                        "opcode": response_data.get("opcode"),
                        "payload": response_data.get("payloadData", "")
                    }

                    with self.file_lock:
                        self.log_path.parent.mkdir(
                            parents=True,
                            exist_ok=True
                        )
                        with self.log_path.open(
                            "a",
                            encoding="utf-8"
                        ) as file:
                            file.write(
                                json.dumps(
                                    item,
                                    ensure_ascii=False
                                ) + "\n"
                            )

                    self.packet_received.emit(item)

            except Exception as exc:
                if not self.stop_event.is_set():
                    import traceback
                    error_path = self.root / "capture_error.log"
                    with error_path.open("a", encoding="utf-8") as error_file:
                        error_file.write(
                            "\n===== "
                            + datetime.now().isoformat()
                            + " =====\n"
                            + traceback.format_exc()
                            + "\n"
                        )
                    self.error_occurred.emit(
                        f"CDP yakalama hatasi: {exc}"
                    )

            finally:
                if ws is not None:
                    with self.socket_lock:
                        if ws in self.sockets:
                            self.sockets.remove(ws)
                    try:
                        ws.close()
                    except Exception:
                        pass

            if not self.stop_event.is_set():
                self.status_changed.emit(
                    "Chrome baglantisi yenileniyor..."
                )
                self.stop_event.wait(2)

        self.status_changed.emit("Paket yakalama durduruldu")

# --- control/tracker_server.py ---
class TrackerServer(QObject):
    message_received = Signal(dict)
    command_result_received = Signal(dict)

    # Kopruye yalnizca oyun sayfasi / tarayici eklentisi erisebilir.
    # Ek origin icin: KO_BRIDGE_ORIGINS="https://a.com,https://b.com"
    ALLOWED_ORIGINS = tuple(
        {"https://play.mykoretro.com", "http://play.mykoretro.com"}
        | {o.strip() for o in os.environ.get("KO_BRIDGE_ORIGINS", "").split(",") if o.strip()}
    )
    ALLOWED_HOSTS = ("127.0.0.1:8766", "localhost:8766")
    MAX_HTTP_BYTES = 4 * 1024 * 1024
    # Istege bagli: ayarlanirsa Tampermonkey tarafi X-KO-Token basligini
    # (WebSocket icin ?token=...) gondermek zorundadir.
    BRIDGE_TOKEN = os.environ.get("KO_BRIDGE_TOKEN", "")

    def _origin_allowed(self, origin):
        if not origin:
            return True
        return (
            origin in self.ALLOWED_ORIGINS
            or origin.startswith(("chrome-extension://", "moz-extension://"))
        )

    def _token_ok(self, supplied):
        if not self.BRIDGE_TOKEN:
            return True
        return hmac.compare_digest(str(supplied), self.BRIDGE_TOKEN)

    def _check_bridge_request(self, method, path, headers):
        """(izinli_mi, cors_origin, red_nedeni) dondurur."""
        host = headers.get("host", "").lower()
        if host and host not in self.ALLOWED_HOSTS:
            return False, "", f"gecersiz Host: {host}"

        origin = headers.get("origin", "")
        if origin and not self._origin_allowed(origin):
            return False, "", f"izinsiz Origin: {origin}"

        if not origin:
            # Baska bir sitenin <img>/no-cors/yonlendirme ile kuyrugu bosaltmasini engelle.
            site = headers.get("sec-fetch-site", "")
            mode = headers.get("sec-fetch-mode", "")
            if site == "cross-site" and mode in ("no-cors", "navigate"):
                return False, "", "capraz-site istek (Origin yok)"

        if method != "OPTIONS" and not self._token_ok(headers.get("x-ko-token", "")):
            return False, "", "token eksik veya yanlis"

        return True, origin, ""

    def __init__(self, parent=None):
        super().__init__(parent)

        self.enabled = False
        self.clients = []
        self.http_buffers = {}
        self._http_origin = {}
        self.http_messages = []
        self.command_queue = deque()
        self.command_results = []
        self.pending_commands = {}
        self.command_timeout_seconds = 10
        self.command_timer = QTimer(self)
        self.command_timer.setInterval(1000)
        self.command_timer.timeout.connect(self._expire_commands)
        self.command_timer.start()

        self.server = QWebSocketServer(
            "KO_Tracker",
            QWebSocketServer.SslMode.NonSecureMode,
            self
        )
        self.server.newConnection.connect(self._accept_connections)
        self.started = self.server.listen(QHostAddress("127.0.0.1"), 8765)

        self.http_server = QTcpServer(self)
        self.http_server.newConnection.connect(self._accept_http_connections)
        self.http_started = self.http_server.listen(
            QHostAddress("127.0.0.1"), 8766
        )

    # WEBSOCKET

    def _accept_connections(self):
        while self.server.hasPendingConnections():
            socket = self.server.nextPendingConnection()
            query = parse_qs(socket.requestUrl().query())
            token = (query.get("token") or [""])[0]
            if not self._origin_allowed(socket.origin()) or not self._token_ok(token):
                print(f"[WS BRIDGE] Reddedildi | Origin={socket.origin()}")
                socket.close()
                socket.deleteLater()
                continue
            self.clients.append(socket)
            socket.disconnected.connect(
                lambda s=socket: self._remove_client(s)
            )
            self._send_state(socket)

    def _remove_client(self, socket):
        if socket in self.clients:
            self.clients.remove(socket)
        socket.deleteLater()

    def _send_state(self, socket):
        socket.sendTextMessage(json.dumps({
            "type": "auto_loot",
            "enabled": self.enabled
        }, ensure_ascii=False))

    def set_enabled(self, enabled):
        self.enabled = bool(enabled)
        message = json.dumps({
            "type": "auto_loot",
            "enabled": self.enabled
        }, ensure_ascii=False)

        for socket in list(self.clients):
            if socket.state() == socket.SocketState.ConnectedState:
                socket.sendTextMessage(message)

    # PYTHON -> BROWSER COMMAND QUEUE

    def enqueue_command(self, command_type, payload=None):
        command = {
            "id": uuid.uuid4().hex,
            "type": str(command_type),
            "payload": payload or {}
        }
        self.command_queue.append(command)
        return command["id"]

    # HTTP BRIDGE

    def _accept_http_connections(self):
        while self.http_server.hasPendingConnections():
            socket = self.http_server.nextPendingConnection()
            self.http_buffers[socket] = b""
            socket.readyRead.connect(lambda s=socket: self._read_http(s))
            socket.disconnected.connect(lambda s=socket: self._remove_http(s))

    def _remove_http(self, socket):
        self.http_buffers.pop(socket, None)
        self._http_origin.pop(socket, None)
        socket.deleteLater()

    def _read_http(self, socket):
        if socket not in self.http_buffers:
            return

        self.http_buffers[socket] += bytes(socket.readAll())
        data = self.http_buffers[socket]

        if len(data) > self.MAX_HTTP_BYTES:
            self._http_response(socket, 413, {"ok": False, "error": "Too large"})
            return

        if b"\r\n\r\n" not in data:
            return

        header, body = data.split(b"\r\n\r\n", 1)
        lines = header.decode("iso-8859-1", errors="replace").split("\r\n")

        if not lines:
            return

        parts = lines[0].split()
        if len(parts) < 2:
            self._http_response(socket, 400, {"ok": False, "error": "Invalid request"})
            return

        method, path = parts[0], parts[1]
        headers = {}

        for line in lines[1:]:
            if ":" in line:
                key, value = line.split(":", 1)
                headers[key.strip().lower()] = value.strip()

        allowed, cors_origin, reason = self._check_bridge_request(method, path, headers)
        if not allowed:
            print(
                f"[HTTP BRIDGE] Reddedildi: {reason} | {method} {path} "
                f"| Origin={headers.get('origin', '')}"
            )
            self._http_response(socket, 403, {"ok": False, "error": "Forbidden"})
            return
        self._http_origin[socket] = cors_origin

        if method == "OPTIONS":
            self._http_response(socket, 200, {"ok": True})
            return

        if method == "GET" and path == "/health":
            self._http_response(socket, 200, {
                "ok": True,
                "service": "KO_Tracker_HTTP",
                "http_port": 8766,
                "websocket_port": 8765,
                "enabled": self.enabled
            })
            return

        if method == "GET" and path == "/messages":
            self._http_response(socket, 200, {
                "ok": True,
                "messages": self.http_messages[-50:]
            })
            return

        if method == "GET" and path == "/commands":
            try:
                commands = list(self.command_queue)
                now = time.monotonic()

                for command in commands:
                    self.pending_commands[command["id"]] = {
                        "command": command,
                        "sent_at": now
                    }

                self._http_response(socket, 200, {
                    "ok": True,
                    "commands": commands
                })
                self.command_queue.clear()

            except Exception as exc:
                error = f"/commands: {type(exc).__name__}: {exc}"
                print(f"[HTTP BRIDGE ERROR] {error}")
                self._http_response(socket, 500, {
                    "ok": False,
                    "error": error
                })
            return
        if method == "POST" and path == "/bridge":
            try:
                length = int(headers.get("content-length", "0"))
            except ValueError:
                length = 0

            if len(body) < length:
                return

            try:
                message = json.loads(body[:length].decode("utf-8"))
                if not isinstance(message, dict):
                    raise ValueError("JSON object required")

                self.http_messages.append(message)
                self.http_messages = self.http_messages[-200:]

                if message.get("type") == "command_result":
                    command_id = message.get("command_id") or message.get("id")
                    if command_id:
                        self.pending_commands.pop(str(command_id), None)

                    self.command_results.append(message)
                    self.command_results = self.command_results[-200:]
                    self.command_result_received.emit(message)
                else:
                    self.message_received.emit(message)

                self._http_response(socket, 200, {
                    "ok": True,
                    "received": True,
                    "count": len(self.http_messages)
                })

            except Exception as exc:
                self._http_response(socket, 400, {
                    "ok": False,
                    "error": str(exc)
                })
            return

        self._http_response(socket, 404, {"ok": False, "error": "Not found"})

    def _expire_commands(self):
        now = time.monotonic()
        expired = []

        for command_id, entry in list(self.pending_commands.items()):
            elapsed = now - entry["sent_at"]
            if elapsed >= self.command_timeout_seconds:
                expired.append((command_id, entry))

        for command_id, entry in expired:
            self.pending_commands.pop(command_id, None)
            command = entry["command"]

            result = {
                "type": "command_timeout",
                "command_id": command_id,
                "command_type": command.get("type", ""),
                "message": "Komut 10 saniye icinde yanitlanmadi."
            }
            self.command_results.append(result)
            self.command_results = self.command_results[-200:]
            self.command_result_received.emit(result)

    def _http_response(self, socket, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        reasons = {
            200: "OK",
            400: "Bad Request",
            403: "Forbidden",
            404: "Not Found",
            413: "Payload Too Large",
            500: "Internal Server Error"
        }

        # CORS: yalnizca dogrulanmis origin'e izin ver ('*' degil).
        origin = self._http_origin.pop(socket, "")
        cors_headers = ""
        if origin:
            cors_headers = (
                f"Access-Control-Allow-Origin: {origin}\r\n"
                "Vary: Origin\r\n"
                "Access-Control-Allow-Methods: GET, POST, OPTIONS\r\n"
                "Access-Control-Allow-Headers: Content-Type, X-KO-Token\r\n"
                "Access-Control-Allow-Private-Network: true\r\n"
            )

        response = (
            f"HTTP/1.1 {status} {reasons.get(status, 'OK')}\r\n"
            "Content-Type: application/json; charset=utf-8\r\n"
            f"{cors_headers}"
            "Connection: close\r\n"
            f"Content-Length: {len(body)}\r\n\r\n"
        ).encode("ascii") + body

        socket.write(response)
        socket.flush()
        socket.disconnectFromHost()

    def close(self):
        self.command_timer.stop()

        for socket in list(self.clients):
            socket.close()
        self.clients.clear()
        self.server.close()
        self.http_server.close()

        for socket in list(self.http_buffers):
            socket.close()
        self.http_buffers.clear()

# --- interface/main_window.py ---
STYLE = """
QMainWindow, QWidget {
    background: #11151c;
    color: #e5eaf2;
    font-family: Segoe UI;
}
QFrame#Sidebar {
    background: #191f29;
    border-right: 1px solid #293241;
}
QLabel#Logo {
    color: #58a6ff;
    font-size: 23px;
    font-weight: bold;
}
QLabel#Subtitle {
    color: #8995a7;
    font-size: 11px;
}
QPushButton#Nav {
    background: transparent;
    color: #aeb9c9;
    text-align: left;
    padding: 13px;
    border: none;
    border-radius: 6px;
    font-size: 13px;
}
QPushButton#Nav:hover, QPushButton#Nav:checked {
    background: #26364b;
    color: #ffffff;
}
QPushButton#Action {
    background: #245c91;
    color: white;
    padding: 9px 18px;
    border: none;
    border-radius: 5px;
    font-weight: bold;
}
QPushButton#Action:hover {
    background: #3278b8;
}
QPushButton#Stop {
    background: #8b343d;
    color: white;
    padding: 9px 18px;
    border: none;
    border-radius: 5px;
    font-weight: bold;
}
QPushButton#Stop:hover {
    background: #ad4650;
}
QPushButton:disabled {
    background: #303946;
    color: #778292;
}
QFrame#Card {
    background: #1a222e;
    border: 1px solid #2b3748;
    border-radius: 9px;
}
QLabel#CardTitle {
    color: #9aa8ba;
    font-size: 12px;
}
QLabel#CardValue {
    color: #ffffff;
    font-size: 24px;
    font-weight: bold;
}
QLabel#PageTitle {
    font-size: 23px;
    font-weight: bold;
}
QTableWidget {
    background: #171e28;
    alternate-background-color: #1c2531;
    gridline-color: #2b3748;
    border: 1px solid #2b3748;
    border-radius: 6px;
}
QHeaderView::section {
    background: #222d3b;
    color: #b9c6d8;
    padding: 9px;
    border: none;
}
"""

# --- interface/main_window.py ---
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("KO_Tracker")
        self.resize(1280, 800)
        self.setMinimumSize(1000, 650)
        self.setStyleSheet(STYLE)

        self.capture_service = None
        self.packet_count = 0
        self.auto_loot_enabled = False
        self.auto_loot_manager = AutoLootManager()
        self.tracker_server = TrackerServer(self)
        self.bridge_message_count = 0
        self.websocket_send_log_path = Path(__file__).resolve().parent / "data" / "ko_websocket_sends.jsonl"
        self.websocket_send_record_count = 0
        self.game_socket_connected = False
        self.game_socket_url = None
        self._socket_send_actions = {}
        self._magic_process_sequence = None
        self.tracker_server.message_received.connect(self.handle_bridge_message)
        self.tracker_server.command_result_received.connect(
            self.handle_bridge_command_result
        )
        self.auto_loot_collected_count = 0

        central = QWidget()
        self.setCentralWidget(central)
        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        self.sidebar = QFrame()
        self.sidebar.setObjectName("Sidebar")
        self.sidebar.setFixedWidth(225)
        side = QVBoxLayout(self.sidebar)
        side.setContentsMargins(15, 25, 15, 18)
        side.setSpacing(9)

        logo = QLabel("KO_TRACKER")
        logo.setObjectName("Logo")
        side.addWidget(logo)

        subtitle = QLabel("KNIGHT ONLINE CONTROL")
        subtitle.setObjectName("Subtitle")
        side.addWidget(subtitle)
        side.addSpacing(30)

        pages = [
            ("Ã¢ËœÂ°   Genel BakÃ„Â±Ã…Å¸", self.dashboard_page),
            ("Ã¢â€“Â£   Paket Ã„Â°zleme", self.packet_page),
            ("Ã¢Å¡â€   Karakter / SavaÃ…Å¸", self.character_page),
            ("Ã¢Å¡â„¢   Otomasyon", self.automation_page),
        ]

        self.stack = QStackedWidget()
        self.nav_buttons = []

        for index, (name, page_func) in enumerate(pages):
            button = QPushButton(name)
            button.setObjectName("Nav")
            button.setCheckable(True)
            button.clicked.connect(
                lambda checked=False, i=index: self.change_page(i)
            )
            side.addWidget(button)
            self.nav_buttons.append(button)
            self.stack.addWidget(page_func())

        side.addStretch()

        version = QLabel("KO_Tracker  |  Ã„Â°lk sÃƒÂ¼rÃƒÂ¼m")
        version.setObjectName("Subtitle")
        side.addWidget(version)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(28, 22, 28, 24)
        content_layout.addWidget(self.stack)

        root.addWidget(self.sidebar)
        root.addWidget(content, 1)

        self.change_page(0)
        self.loot_panel_timer = QTimer(self)
        self.loot_panel_timer.setInterval(500)
        self.loot_panel_timer.timeout.connect(self.update_auto_loot_panel)
        self.loot_panel_timer.start()
        self.update_auto_loot_panel()
        QTimer.singleShot(1500, self.send_bridge_ping)

    def change_page(self, index):
        self.stack.setCurrentIndex(index)
        for i, button in enumerate(self.nav_buttons):
            button.setChecked(i == index)

    def page_container(self, title, description):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(18)

        heading = QLabel(title)
        heading.setObjectName("PageTitle")
        layout.addWidget(heading)

        desc = QLabel(description)
        desc.setStyleSheet("color:#8995a7;")
        layout.addWidget(desc)
        return page, layout

    def make_card(self, title, value, detail):
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(17, 15, 17, 15)

        name = QLabel(title)
        name.setObjectName("CardTitle")
        number = QLabel(value)
        number.setObjectName("CardValue")
        info = QLabel(detail)
        info.setObjectName("Subtitle")

        layout.addWidget(name)
        layout.addSpacing(8)
        layout.addWidget(number)
        layout.addSpacing(5)
        layout.addWidget(info)
        return card

    def dashboard_page(self):
        page, layout = self.page_container(
            "Genel BakÃ„Â±Ã…Å¸",
            "Knight Online oturumunun anlÃ„Â±k durumunu buradan takip edeceÃ„Å¸iz."
        )

        cards = QHBoxLayout()
        cards.setSpacing(14)
        cards.addWidget(self.make_card(
            "BAÃ„ÂLANTI", "Bekleniyor", "HenÃƒÂ¼z baÃ„Å¸lantÃ„Â± kurulmadÃ„Â±"
        ))
        cards.addWidget(self.make_card(
            "KARAKTER", "Ã¢â‚¬â€", "Karakter bilgisi bekleniyor"
        ))
        cards.addWidget(self.make_card(
            "HEDEF", "Ã¢â‚¬â€", "Aktif hedef bulunmuyor"
        ))
        cards.addWidget(self.make_card(
            "PAKET", "0", "Bu oturumda iÃ…Å¸lenen paket"
        ))
        layout.addLayout(cards)

        section = QLabel("Sistem Durumu")
        section.setStyleSheet("font-size:17px;font-weight:bold;")
        layout.addWidget(section)

        status = QFrame()
        status.setObjectName("Card")
        status_layout = QVBoxLayout(status)
        status_layout.setContentsMargins(18, 18, 18, 18)

        for text in [
            "Ã¢â‚¬Â¢  Paket yakalama motoru: HazÃ„Â±r",
            "Ã¢â‚¬Â¢  Protokol analiz motoru: HazÃ„Â±r",
            "Ã¢â‚¬Â¢  Karakter takip modÃƒÂ¼lÃƒÂ¼: HazÃ„Â±r",
            "Ã¢â‚¬Â¢  SavaÃ…Å¸ takip modÃƒÂ¼lÃƒÂ¼: HazÃ„Â±r",
            "Ã¢â‚¬Â¢  Veri tabanÃ„Â±: HenÃƒÂ¼z baÃ„Å¸lanmadÃ„Â±",
        ]:
            label = QLabel(text)
            label.setStyleSheet("color:#aebbd0;padding:5px;")
            status_layout.addWidget(label)

        layout.addWidget(status)
        layout.addStretch()
        return page

    def packet_page(self):
        page, layout = self.page_container(
            "Paket Ã„Â°zleme",
            "Chrome ÃƒÂ¼zerinden gelen ve giden oyun paketlerini canlÃ„Â± izle."
        )

        controls = QHBoxLayout()

        self.start_button = QPushButton("Ã¢â€“Â¶  YAKALAMAYI BAÃ…ÂLAT")
        self.start_button.setObjectName("Action")
        self.start_button.clicked.connect(self.start_capture)

        self.stop_button = QPushButton("Ã¢â€“Â   DURDUR")
        self.stop_button.setObjectName("Stop")
        self.stop_button.setEnabled(False)
        self.stop_button.clicked.connect(self.stop_capture)

        self.capture_status = QLabel("HazÃ„Â±r - Yakalama baÃ…Å¸latÃ„Â±lmadÃ„Â±")
        self.capture_status.setStyleSheet("color:#aebbd0;")

        controls.addWidget(self.start_button)
        controls.addWidget(self.stop_button)
        controls.addSpacing(12)
        controls.addWidget(self.capture_status, 1)
        layout.addLayout(controls)

        self.packet_table = QTableWidget(0, 5)
        self.packet_table.setHorizontalHeaderLabels([
            "Zaman", "YÃƒÂ¶n", "Opcode", "Uzunluk", "Paket Ã„Â°ÃƒÂ§eriÃ„Å¸i"
        ])
        self.packet_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.packet_table.setAlternatingRowColors(True)
        self.packet_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )
        self.packet_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.packet_table.verticalHeader().setVisible(False)
        layout.addWidget(self.packet_table)

        self.packet_total = QLabel("Toplam yakalanan paket: 0")
        self.packet_total.setStyleSheet("color:#8995a7;")
        layout.addWidget(self.packet_total)

        return page

    def start_capture(self):
        if self.capture_service is not None:
            if self.capture_service.isRunning():
                return

        self.packet_count = 0
        self.packet_table.setRowCount(0)
        self.packet_total.setText("Toplam yakalanan paket: 0")

        self.live_analyzer = LiveAnalyzer()

        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.capture_status.setText("BaÃ…Å¸latÃ„Â±lÃ„Â±yor...")

        self.capture_service = CaptureService(self)
        self.capture_service.packet_received.connect(self.add_packet)
        self.capture_service.status_changed.connect(self.set_capture_status)
        self.capture_service.error_occurred.connect(self.show_capture_error)
        self.capture_service.finished.connect(self.capture_finished)
        self.capture_service.start()

    def stop_capture(self):
        if self.capture_service is not None:
            self.stop_button.setEnabled(False)
            self.capture_status.setText("Durduruluyor...")
            self.capture_service.stop()

    def set_capture_status(self, message):
        self.capture_status.setText(message)

    def show_capture_error(self, message):
        self.capture_status.setText("Hata: " + message)

    def capture_finished(self):
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        if self.capture_status.text() != "BaÃ„Å¸lantÃ„Â± kurulamadÃ„Â±":
            self.capture_status.setText("Yakalama durduruldu")

    def add_packet(self, item):
        self.packet_count += 1

        payload = str(item.get("payload", ""))
        preview = payload.replace("\\n", " ")[:180]

        values = [
            item.get("time", ""),
            item.get("direction", ""),
            str(item.get("opcode", "")),
            str(len(payload)),
            preview
        ]

        row = self.packet_table.rowCount()
        self.packet_table.insertRow(row)

        for column, value in enumerate(values):
            cell = QTableWidgetItem(value)
            if column == 1:
                color = (
                    QColor("#68b98a")
                    if value == "GELEN"
                    else QColor("#e0ae62")
                )
                cell.setForeground(color)
            if column == 4:
                cell.setToolTip(payload)
            self.packet_table.setItem(row, column, cell)

        if self.packet_table.rowCount() > 1000:
            self.packet_table.removeRow(0)

        self.packet_table.scrollToBottom()
        self.packet_total.setText(
            f"Toplam yakalanan paket: {self.packet_count}"
        )

        if self.live_analyzer is not None:
            result = self.live_analyzer.process(item)
            self.update_character_display(result)

            if any(
                isinstance(e, dict) and e.get("type") == "key_received"
                for e in result.get("events", [])
            ):
                # Yeni oturum: eski giden sayac/dis baslik artik gecersiz.
                self._outgoing_transport_header = None
                self._outgoing_packet_counter = None
                self._outgoing_transport_seen_at = None
                self._frame_selftest_count = 0
                print("[SESSION] Yeni oturum anahtari alindi; giden takip sifirlandi.")

            decoded = result.get("decoded_packets", [])
            events = result.get("events", [])
            errors = result.get("errors", [])

            if decoded or events or errors:
                import os
                import json
                from datetime import datetime

                log_path = os.path.join(
                    os.path.dirname(os.path.abspath(__file__)),
                    "loot_packet_log.txt"
                )

                record = {
                    "time": datetime.now().isoformat(timespec="milliseconds"),
                    "capture_time": item.get("time", ""),
                    "url": item.get("url", ""),
                    "raw_direction": item.get("direction", ""),
                    "raw_base64": item.get("payload", ""),
                    "decoded_packets": decoded,
                    "loot_events": events,
                    "errors": errors,
                }

                with open(log_path, "a", encoding="utf-8") as log:
                    log.write(json.dumps(record, ensure_ascii=False) + "\n")

    def character_page(self):
        page, layout = self.page_container(
            "Karakter ve SavaÃ…Å¸",
            "CanlÃ„Â± yakalanan oyun paketlerinden ÃƒÂ§ÃƒÂ¶zÃƒÂ¼mlenen karakter ve hedef bilgileri."
        )

        cards = QHBoxLayout()
        cards.setSpacing(14)

        def live_card(title):
            card = QFrame()
            card.setObjectName("Card")
            box = QVBoxLayout(card)
            box.setContentsMargins(17, 15, 17, 15)

            name = QLabel(title)
            name.setObjectName("CardTitle")
            value = QLabel("?")
            value.setObjectName("CardValue")
            detail = QLabel("Veri bekleniyor")
            detail.setObjectName("Subtitle")

            box.addWidget(name)
            box.addSpacing(8)
            box.addWidget(value)
            box.addSpacing(5)
            box.addWidget(detail)

            cards.addWidget(card)
            return value, detail

        self.hp_value, self.hp_detail = live_card("KARAKTER HP")
        self.mp_value, self.mp_detail = live_card("KARAKTER MP")
        self.exp_value, self.exp_detail = live_card("EXP")
        self.target_value, self.target_detail = live_card("HEDEF HP")

        layout.addLayout(cards)

        self.character_info = QLabel("Karakter bilgisi bekleniyor.")
        self.character_info.setObjectName("Card")
        self.character_info.setStyleSheet(
            "background:#1a222e; padding:16px; color:#c5d0df;"
        )
        self.character_info.setWordWrap(True)
        layout.addWidget(self.character_info)

        self.combat_info = QLabel("HenÃƒÂ¼z hedef veya hasar verisi yok.")
        self.combat_info.setObjectName("Card")
        self.combat_info.setStyleSheet(
            "background:#1a222e; padding:16px; color:#c5d0df;"
        )
        self.combat_info.setWordWrap(True)
        layout.addWidget(self.combat_info)

        self.magic_process_button = QPushButton(
            "TEST: 207540 SALDIRI YETENEĞİNİ GÖNDER"
        )
        self.magic_process_button.setObjectName("PrimaryButton")
        self.magic_process_button.clicked.connect(
            self.dispatch_magic_process_test
        )
        layout.addWidget(self.magic_process_button)

        self.magic_process_status = QLabel(
            "Gönderim için oyun bağlantısı, oturum anahtarı ve hedef bilgisi bekleniyor."
        )
        self.magic_process_status.setObjectName("Subtitle")
        self.magic_process_status.setWordWrap(True)
        layout.addWidget(self.magic_process_status)

        loot_panel = QFrame()
        loot_panel.setObjectName("Card")
        loot_grid = QGridLayout(loot_panel)
        loot_grid.setContentsMargins(16, 12, 16, 12)
        loot_grid.setHorizontalSpacing(24)
        loot_grid.setVerticalSpacing(10)

        self._loot_panel_labels = {}

        def loot_metric(title, initial, row, column):
            cell = QVBoxLayout()
            caption = QLabel(title)
            caption.setObjectName("CardTitle")
            value = QLabel(initial)
            value.setStyleSheet(
                "color:#ffffff;font-size:16px;font-weight:bold;"
            )
            cell.addWidget(caption)
            cell.addWidget(value)
            loot_grid.addLayout(cell, row, column)
            self._loot_panel_labels[title] = value

        loot_metric("Otomatik Loot", "Kapal?", 0, 0)
        loot_metric("Aktif sand?k", "-", 0, 1)
        loot_metric("Kuyruktaki sand?k", "0", 1, 0)
        loot_metric("Bekleyen i?lem", "Yok", 1, 1)
        loot_metric("Toplanan e?ya", "0", 2, 0)
        loot_metric("Tamamlanan sand?k", "0", 2, 1)

        loot_metric("YÃ¶neticiye gelen olay", "0", 3, 0)
        loot_metric("Kutu durumlarÄ±", "Yok", 3, 1)
        layout.addWidget(loot_panel)

        loot_title = QLabel("YER EÃ…ÂYALARI / LOOT TAKÃ„Â°BÃ„Â°")
        loot_title.setObjectName("CardTitle")
        layout.addWidget(loot_title)

        self.loot_table = QTableWidget(0, 5)
        self.loot_table.setHorizontalHeaderLabels([
            "Zaman", "Ã„Â°Ã…Å¸lem", "SandÃ„Â±k ID", "EÃ…Å¸ya ID", "Miktar / Detay"
        ])
        self.loot_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.loot_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.loot_table.setSelectionMode(QTableWidget.SingleSelection)
        self.loot_table.verticalHeader().setVisible(False)
        self.loot_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeToContents
        )
        self.loot_table.horizontalHeader().setStretchLastSection(True)
        self.loot_table.setMinimumHeight(190)
        self.loot_table.setMaximumHeight(260)
        layout.addWidget(self.loot_table)

        layout.addStretch()
        return page

    def update_character_display(self, result):
        if not hasattr(self, "hp_value"):
            return

        character = result.get("character")
        target = result.get("target")

        if character:
            hp = character.get("hp", "?")
            max_hp = character.get("max_hp", "?")
            mp = character.get("mp", "?")
            max_mp = character.get("max_mp", "?")
            exp = character.get("exp", "?")
            max_exp = character.get("max_exp", "?")

            self.hp_value.setText(f"{hp} / {max_hp}")
            self.mp_value.setText(f"{mp} / {max_mp}")
            self.exp_value.setText(str(exp))

            self.hp_detail.setText("Can puanÃ„Â±")
            self.mp_detail.setText("Mana puanÃ„Â±")
            self.exp_detail.setText(f"Maksimum: {max_exp}")

            name = character.get("name", "Bilinmiyor")
            level = character.get("level", "?")
            gold = character.get("gold", "?")
            x = character.get("x", "?")
            y = character.get("y", "?")
            z = character.get("z", "?")

            self.character_info.setText(
                f"Karakter: {name} | Seviye: {level} | Gold: {gold}\n"
                f"Konum: X: {x} | Y: {y} | Z: {z}"
            )

        if target:
            hp = target.get("hp", "?")
            maximum = target.get("max_hp", "?")
            damage = target.get("damage", 0)

            self.target_value.setText(f"{hp} / {maximum}")
            self.target_detail.setText(f"Toplam hasar: {damage}")

            summary = self.live_analyzer.combat_tracker.get_summary(
                target.get("id")
            )

            self.combat_info.setText(
                f"HEDEF ID: {target.get('id', '?')}\n"
                f"Hedef HP: {hp} / {maximum}\n"
                f"Bu hedefe toplam hasar: {summary['total_damage']}\n"
                f"VuruÃ…Å¸ sayÃ„Â±sÃ„Â±: {summary['hit_count']}"
            )

        events = result.get("events", [])
        self.auto_loot_manager.process_events(events)
        self.dispatch_auto_loot_action()

        for event in events:
            if not isinstance(event, dict):
                continue
            if event.get("type") == "item_get_result":
                try:
                    if int(event.get("result", 0)) in (1, 2, 5):
                        self.auto_loot_collected_count += 1
                except (TypeError, ValueError):
                    pass

        for event in events:
            if isinstance(event, dict) and event.get("type", "").startswith(
                ("loot_", "bundle_", "item_get_")
            ):
                self.add_loot_event(event)

        if events and not character and not target:
            self.capture_status.setText(
                f"Paket ÃƒÂ§ÃƒÂ¶zÃƒÂ¼mlendi: {len(events)} olay"
            )



    def update_auto_loot_panel(self):
        labels = getattr(self, "_loot_panel_labels", None)
        if not labels:
            return

        snapshot = self.auto_loot_manager.snapshot()
        active_id = snapshot.get("active_bundle_id")
        pending = snapshot.get("pending_action") or {}

        if pending.get("type") == "open_bundle":
            pending_text = f"Sand?k a?ma: {pending.get('bundle_id')}"
        elif pending.get("type") == "get_item":
            pending_text = (
                f"E?ya alma: {pending.get('item_id')} "
                f"(Slot: {pending.get('slot')})"
            )
        else:
            pending_text = "Yok"

        completed = sum(
            1 for state in snapshot.get("states", {}).values()
            if state.get("state") == "completed"
        )

        state_counts = {}
        for state in snapshot.get("states", {}).values():
            name = state.get("state", "unknown")
            state_counts[name] = state_counts.get(name, 0) + 1

        states_text = " | ".join(
            f"{name}: {count}" for name, count in sorted(state_counts.items())
        ) or "Yok"

        values = {
            "YÃ¶neticiye gelen olay": str(snapshot.get("events_seen", 0)),
            "Kutu durumlarÄ±": states_text,
            "Otomatik Loot": "A??k" if snapshot.get("enabled") else "Kapal?",
            "Aktif sand?k": str(active_id) if active_id is not None else "-",
            "Kuyruktaki sand?k": str(snapshot.get("queued", 0)),
            "Bekleyen i?lem": pending_text,
            "Toplanan e?ya": str(self.auto_loot_collected_count),
            "Tamamlanan sand?k": str(completed),
        }

        for key, value in values.items():
            label = labels.get(key)
            if label:
                label.setText(value)

    def add_loot_event(self, event):
        if not hasattr(self, "loot_table"):
            return

        event_type = event.get("type", "")
        bundle_id = event.get("bundle_id", "")
        item_id = ""
        detail = ""
        action = ""

        if event_type == "loot_drop":
            action = "SandÃ„Â±k dÃƒÂ¼Ã…Å¸tÃƒÂ¼"
            detail = f"Yarat?k ID: {event.get('mob_id', '?')}"

        elif event_type == "bundle_open_request":
            action = "SandÃ„Â±k aÃƒÂ§Ã„Â±lÃ„Â±yor"

        elif event_type == "bundle_contents":
            slots = event.get("slots", [])
            added = False

            for slot in slots:
                slot_item = slot.get("item_id", 0)
                amount = slot.get("amount", 0)
                if not slot_item:
                    continue

                self._insert_loot_row(
                    "SandÃ„Â±k iÃƒÂ§eriÃ„Å¸i",
                    bundle_id,
                    slot_item,
                    str(amount)
                )
                added = True

            if not added:
                self._insert_loot_row(
                    "SandÃ„Â±k iÃƒÂ§eriÃ„Å¸i",
                    bundle_id,
                    "",
                    f"Bo? veya sonu?: {event.get('result', '?')}"
                )
            return

        elif event_type == "item_get_request":
            action = "EÃ…Å¸ya alÃ„Â±nÃ„Â±yor"
            item_id = event.get("item_id", "")

        elif event_type == "item_get_result":
            result_code = event.get("result", "?")
            action = "EÃ…Å¸ya alÃ„Â±ndÃ„Â±" if result_code == 1 else "E?ya alma sonucu"
            item_id = event.get("item_id", "")
            detail = (
                f"Miktar: {event.get('amount', '?')} | "
                f"Gold: {event.get('total_gold', '?')} | "
                f"Sonu?: {result_code}"
            )

        else:
            return

        self._insert_loot_row(action, bundle_id, item_id, detail)

    def _insert_loot_row(self, action, bundle_id, item_id, detail):
        table = self.loot_table
        row = table.rowCount()
        table.insertRow(row)

        values = [
            datetime.now().strftime("%H:%M:%S"),
            str(action),
            str(bundle_id),
            str(item_id),
            str(detail)
        ]

        for column, value in enumerate(values):
            table.setItem(row, column, QTableWidgetItem(value))

        while table.rowCount() > 200:
            table.removeRow(0)

        table.scrollToBottom()

    def automation_page(self):
        page, layout = self.page_container(
            "Otomasyon",
            "Otomasyon modÃƒÂ¼llerinin yapÃ„Â±landÃ„Â±rma ve kontrol alanÃ„Â±."
        )

        self.bridge_status = QLabel("HTTP koprusu: Hazir - mesaj bekleniyor")
        self.bridge_status.setObjectName("Card")
        self.bridge_status.setStyleSheet(
            "background:#1a222e;padding:12px;color:#aebbd0;"
        )
        layout.addWidget(self.bridge_status)

        modules = [
            ("Otomatik SaldÃ„Â±rÃ„Â±", "Hedefe saldÃ„Â±rÃ„Â± kontrolÃƒÂ¼"),
            ("Otomatik YaratÃ„Â±k Arama", "Uygun hedefleri tarama"),
            ("Otomatik Loot", "Yerdeki eÃ…Å¸yalarÃ„Â± toplama"),
            ("Otomatik Pot / Skill", "HP, MP ve yetenek takibi"),
            ("Parti YÃƒÂ¶netimi", "Parti ÃƒÂ¼yelerini takip etme"),
            ("Ãƒâ€¡oklu Karakter", "Birden fazla karakteri yÃƒÂ¶netme"),
        ]

        grid = QGridLayout()
        grid.setSpacing(14)

        for i, (title, detail) in enumerate(modules):
            card = QFrame()
            card.setObjectName("Card")
            box = QVBoxLayout(card)
            box.setContentsMargins(16, 14, 16, 14)
            box.setSpacing(6)

            name = QLabel(title)
            name.setObjectName("CardTitle")
            name.setWordWrap(True)

            status = QLabel("HazÃ„Â±rlanÃ„Â±yor")
            status.setStyleSheet(
                "font-size:14px;font-weight:bold;color:#58a6ff;"
            )

            info = QLabel(detail)
            info.setObjectName("Subtitle")
            info.setWordWrap(True)

            box.addWidget(name)
            box.addWidget(status)
            box.addWidget(info)

            if title == "Otomatik Loot":
                self.auto_loot_checkbox = QCheckBox("Otomatik Loot'u etkinle?tir")
                self.auto_loot_checkbox.setChecked(self.auto_loot_enabled)
                self.auto_loot_checkbox.toggled.connect(
                    self.set_auto_loot_enabled
                )
                box.addWidget(self.auto_loot_checkbox)

            grid.addWidget(card, i // 2, i % 2)

        layout.addLayout(grid)
        layout.addStretch()
        return page




    def handle_bridge_message(self, message):
        """Tampermonkey koprusu ve oyun WebSocket durumunu yonetir."""
        if not isinstance(message, dict):
            return

        self.bridge_message_count += 1

        message_type = str(message.get("type", "unknown"))

        if message_type == "websocket_send_batch":
            records = message.get("records", [])

            # Son giden paketin dis basligini ve paket sayacini takip et.
            if isinstance(records, list):
                for record in records:
                    if not isinstance(record, dict):
                        continue
                    try:
                        raw = base64.b64decode(record.get("dataBase64", ""))
                        if "/tcp/" not in str(record.get("url", "")):
                            continue
                        analyzer = getattr(self, "live_analyzer", None)
                        key_bytes = getattr(analyzer, "key_bytes", None)
                        if key_bytes is None:
                            continue

                        frames = extract_frames(raw)

                        # Teshis: ilk gercek paketlerde cerceve uretimini dogrula.
                        done = getattr(self, "_frame_selftest_count", 0)
                        if len(frames) == 1 and done < 20:
                            self._frame_selftest_count = done + 1
                            ok, detail = verify_outgoing_frame(raw, key_bytes)
                            print(
                                "[FRAME SELFTEST] "
                                + ("OK" if ok else "BASARISIZ")
                                + " | " + detail
                            )

                        for body in frames:
                            decoded = crypt(body, key_bytes)
                            if len(decoded) < 9:
                                continue
                            self._outgoing_transport_header = raw[:9]
                            self._outgoing_transport_tick = struct.unpack_from(
                                "<H", raw, 1
                            )[0]
                            self._outgoing_packet_counter = struct.unpack_from(
                                "<I", decoded, 0
                            )[0]
                            self._outgoing_transport_seen_at = time.monotonic()
                    except Exception as exc:
                        print("[WS FRAME TRACK] Takip hatasi:", exc)

            if isinstance(records, list) and records:
                try:
                    self.websocket_send_log_path.parent.mkdir(
                        parents=True,
                        exist_ok=True
                    )

                    with self.websocket_send_log_path.open(
                        "a",
                        encoding="utf-8"
                    ) as log_file:
                        for record in records:
                            if isinstance(record, dict):
                                log_file.write(
                                    json.dumps(
                                        record,
                                        ensure_ascii=False
                                    ) + "\n"
                                )
                                self.websocket_send_record_count += 1

                    print(
                        "[WEBSOCKET LOG] Kaydedilen toplam kayit: "
                        + str(self.websocket_send_record_count)
                    )

                except Exception as exc:
                    print("[WEBSOCKET LOG] Kayit hatasi:", exc)
        if message_type == "websocket_send_batch":
            analyzer = getattr(self, "live_analyzer", None)

            if analyzer is None:
                print("[WS DECODE] LiveAnalyzer hazir degil.")
            elif analyzer.key_bytes is None:
                print("[WS DECODE] Sifre anahtari henuz yuklenmedi.")
            else:
                decoded_path = self.websocket_send_log_path.parent / "ko_websocket_decoded.jsonl"
                decoded_total = 0

                for record in records:
                    if not isinstance(record, dict):
                        continue

                    payload_b64 = record.get("dataBase64", "")
                    packet_url = str(record.get("url", ""))

                    if not payload_b64 or "/tcp/" not in packet_url:
                        continue

                    item = {
                        "url": packet_url,
                        "direction": "GIDEN",
                        "payload": payload_b64,
                        "time": record.get("timestamp", ""),
                    }

                    result = analyzer.process(item)

                    if result.get("decoded_packets") or result.get("events") or result.get("errors"):
                        output = {
                            "sendNumber": record.get("sendNumber"),
                            "byteLength": record.get("byteLength"),
                            "decoded_packets": result.get("decoded_packets", []),
                            "events": result.get("events", []),
                            "errors": result.get("errors", []),
                        }

                        with decoded_path.open("a", encoding="utf-8") as log_file:
                            log_file.write(json.dumps(output, ensure_ascii=False) + "\n")

                        decoded_total += result.get("decoded_count", 0)

                print("[WS DECODE] Cozulen paket sayisi:", decoded_total)
        source = str(message.get("source", "browser"))
        url = str(message.get("url", ""))

        if not hasattr(self, "game_socket_connections"):
            self.game_socket_connections = {}

        if not hasattr(self, "game_socket_pending"):
            self.game_socket_pending = {}

        is_game_socket = "/tcp/" in url

        if is_game_socket:
            socket_id = str(
                message.get("socket_id")
                or message.get("connection_id")
                or url
            )

            if message_type == "websocket_created":
                self.game_socket_pending[socket_id] = url

            elif message_type == "websocket_opened":
                self.game_socket_pending.pop(socket_id, None)
                self.game_socket_connections[socket_id] = url

            elif message_type in ("websocket_closed", "websocket_error"):
                self.game_socket_pending.pop(socket_id, None)
                self.game_socket_connections.pop(socket_id, None)

            self.game_socket_connected = bool(
                self.game_socket_connections
            )

            if self.game_socket_connected:
                self.game_socket_url = next(
                    iter(self.game_socket_connections.values())
                )
            else:
                self.game_socket_url = None

        if hasattr(self, "bridge_status"):
            if self.game_socket_connected:
                self.bridge_status.setText(
                    "OYUN SUNUCUSU: BAGLI | 15001 | "
                    + str(self.game_socket_url)
                    + " | Aktif baglanti: "
                    + str(len(self.game_socket_connections))
                )
            elif is_game_socket and message_type == "websocket_created":
                self.bridge_status.setText(
                    "OYUN SUNUCUSU: BAGLANTI KURULUYOR | 15001"
                )
            elif is_game_socket and message_type == "websocket_error":
                self.bridge_status.setText(
                    "OYUN SUNUCUSU: BAGLANTI HATASI | 15001"
                )
            else:
                self.bridge_status.setText(
                    f"HTTP koprusu: BAGLI | Son mesaj: {message_type} | "
                    f"Kaynak: {source} | Toplam: {self.bridge_message_count}"
                )

        print(
            f"[HTTP BRIDGE] Mesaj #{self.bridge_message_count}: "
            f"{message_type} | {message}"
        )

    def send_bridge_ping(self):
        command_id = self.tracker_server.enqueue_command("bridge_ping")
        print(f"[HTTP BRIDGE] Tarayiciya ping komutu gonderildi: {command_id}")

    def handle_bridge_command_result(self, message):
        command_id = str(message.get("command_id", ""))
        success = bool(message.get("success", message.get("ok", False)))
        detail = message.get("message", message.get("error", ""))

        pending = self._socket_send_actions.pop(command_id, None)

        if pending:
            kind = pending.get("kind")

            if success:
                self._outgoing_packet_counter = pending["packet_counter"]
                label = pending.get("label", "Oyun paketi")
                print(
                    f"[WS SEND] Tarayıcı socket.send çağrısını yaptı: "
                    f"{label} | Sayaç: {pending['packet_counter']}"
                )

                if kind == "magic_process":
                    stage = int(pending.get("sequence_stage", 0))
                    if stage >= 3:
                        self._magic_process_sequence = None
                        self.magic_process_status.setText(
                            "CASTING → FLYING → EFFECTING gönderim çağrıları tamamlandı. "
                            "Bu sonuç, sunucunun saldırıyı kabul ettiğini tek başına kanıtlamaz."
                        )
                    else:
                        self._dispatch_next_magic_process_stage()
            else:
                if kind == "auto_loot":
                    manager = self.auto_loot_manager
                    if manager.pending_action:
                        manager.pending_since = 0
                elif kind == "magic_process":
                    self._magic_process_sequence = None
                    if hasattr(self, "magic_process_status"):
                        self.magic_process_status.setText(
                            "MAGIC PROCESS aşama gönderimi başarısız; "
                            "kalan aşamalar durduruldu: " + str(detail)
                        )
                print(f"[WS SEND] Gönderim başarısız: {detail}")

        if hasattr(self, "bridge_status"):
            state = (
                "GÖNDERİM ÇAĞRISI BAŞARILI"
                if success else "KOMUT HATASI"
            )
            self.bridge_status.setText(
                f"HTTP köprüsü: {state} | Sonuç: {detail}"
            )

        print(
            f"[HTTP BRIDGE] Komut sonucu | ID: {command_id} "
            f"| Başarılı: {success} | {detail}"
        )

    def set_auto_loot_enabled(self, enabled):
        self.auto_loot_enabled = bool(enabled)
        self.auto_loot_manager.set_enabled(self.auto_loot_enabled)
        self.tracker_server.set_enabled(self.auto_loot_enabled)
        self.update_auto_loot_panel()

    def dispatch_magic_process_test(self):
        """207540 yeteneğinin gözlenen CASTING -> FLYING -> EFFECTING akışını başlatır."""
        if not self.game_socket_connected:
            self.magic_process_status.setText("Gönderilemedi: oyun WebSocket bağlantısı yok.")
            return

        connections = getattr(self, "game_socket_connections", {})
        if not connections:
            self.magic_process_status.setText("Gönderilemedi: aktif oyun soketi bulunamadı.")
            return

        if self._socket_send_actions or self._magic_process_sequence:
            self.magic_process_status.setText(
                "Gönderilemedi: başka bir gönderim veya MAGIC PROCESS dizisi devam ediyor."
            )
            return

        analyzer = getattr(self, "live_analyzer", None)
        character = getattr(analyzer, "character", {})
        target = getattr(getattr(analyzer, "target_tracker", None), "current", None)
        source_id = character.get("id") if isinstance(character, dict) else None
        target_id = target.get("id") if isinstance(target, dict) else None

        if source_id is None:
            self.magic_process_status.setText("Gönderilemedi: karakter ID'si henüz alınmadı.")
            return
        if target_id is None:
            self.magic_process_status.setText(
                "Gönderilemedi: önce oyunda bir hedef seçip hedef bilgisinin yakalanmasını bekle."
            )
            return

        self._magic_process_sequence = {
            "skill_id": 207540,
            "source_id": int(source_id),
            "target_id": int(target_id),
            "socket_id": next(reversed(connections)),
            "stages": [1, 2, 3],
        }
        print(
            "[MAGIC PROCESS] Gözlenen aşama dizisi başlatıldı | "
            f"Skill: 207540 | Source: {source_id} | Target: {target_id} | "
            "Aşamalar: CASTING -> FLYING -> EFFECTING"
        )
        self._dispatch_next_magic_process_stage()

    def _dispatch_next_magic_process_stage(self):
        """Sıradaki MAGIC PROCESS aşamasını önceki socket.send sonucu geldikten sonra yollar."""
        sequence = self._magic_process_sequence
        if not sequence or self._socket_send_actions:
            return

        if not sequence["stages"]:
            self._magic_process_sequence = None
            return

        analyzer = getattr(self, "live_analyzer", None)
        key_bytes = getattr(analyzer, "key_bytes", None)
        header = getattr(self, "_outgoing_transport_header", None)
        last_counter = getattr(self, "_outgoing_packet_counter", None)
        seen_at = getattr(self, "_outgoing_transport_seen_at", None)

        if key_bytes is None or len(key_bytes) != 8:
            self._magic_process_sequence = None
            self.magic_process_status.setText(
                "Durduruldu: oturum şifreleme anahtarı hazır değil."
            )
            return
        if header is None or len(header) != 9 or last_counter is None or seen_at is None:
            self._magic_process_sequence = None
            self.magic_process_status.setText(
                "Durduruldu: oyun taşıma başlığı/sayacı hazır değil."
            )
            return

        stage = int(sequence["stages"].pop(0))
        stage_names = {1: "CASTING", 2: "FLYING", 3: "EFFECTING"}

        try:
            game_payload = struct.pack(
                "<BBIhh6h",
                0x31,
                stage,
                int(sequence["skill_id"]),
                int(sequence["source_id"]),
                int(sequence["target_id"]),
                0, 0, 0, 0, 0, 0
            )

            if len(game_payload) != 22:
                raise ValueError(
                    f"MAGIC PROCESS boyutu 22 yerine {len(game_payload)} bayt"
                )

            packet_counter = (int(last_counter) + 1) & 0xFFFFFFFF
            elapsed_ms = int((time.monotonic() - seen_at) * 1000)
            tick = (
                int(self._outgoing_transport_tick) + elapsed_ms
            ) & 0xFFFF

            outgoing_header = bytearray(header)
            outgoing_header[1:3] = struct.pack("<H", tick)

            frame = build_outgoing_frame(
                game_payload,
                packet_counter,
                bytes(outgoing_header),
                key_bytes
            )

            command_id = self.tracker_server.enqueue_command(
                "socket_send",
                {
                    "socket_id": sequence["socket_id"],
                    "data_base64": base64.b64encode(frame).decode("ascii")
                }
            )

            self._socket_send_actions[command_id] = {
                "kind": "magic_process",
                "label": (
                    f"0x31 {stage_names[stage]} | Skill 207540 | "
                    f"Source {sequence['source_id']} | Target {sequence['target_id']}"
                ),
                "packet_counter": packet_counter,
                "sequence_stage": stage,
            }

            self.magic_process_status.setText(
                f"{stage_names[stage]} gönderim kuyruğuna verildi. "
                f"Aşama: {stage}/3 | Sayaç: {packet_counter} | Çerçeve: {len(frame)} bayt"
            )
            print(
                f"[MAGIC PROCESS] 0x31 {stage_names[stage]} kuyruğa alındı | "
                f"Skill: 207540 | Source: {sequence['source_id']} | "
                f"Target: {sequence['target_id']} | Payload: {game_payload.hex(' ')} | "
                f"Frame: {len(frame)} bayt | Sayaç: {packet_counter} | Komut: {command_id}"
            )

        except Exception as exc:
            self._magic_process_sequence = None
            self.magic_process_status.setText(
                "MAGIC PROCESS hazırlama hatası; kalan aşamalar durduruldu: " + str(exc)
            )
            print("[MAGIC PROCESS] Hazırlama hatası:", exc)

    def dispatch_auto_loot_action(self):
        if not self.auto_loot_enabled or not self.game_socket_connected:
            return

        connections = getattr(self, "game_socket_connections", {})
        if not connections:
            return

        header = getattr(self, "_outgoing_transport_header", None)
        last_counter = getattr(self, "_outgoing_packet_counter", None)
        seen_at = getattr(self, "_outgoing_transport_seen_at", None)

        analyzer = getattr(self, "live_analyzer", None)
        key_bytes = getattr(analyzer, "key_bytes", None)

        # Oturum verileri hazır değilken loot işlemini pending durumuna alma.
        if header is None or last_counter is None or seen_at is None:
            return
        if key_bytes is None or len(key_bytes) != 8 or len(header) != 9:
            return

        # Aynı anda yalnızca bir socket_send komutu beklet.
        if self._socket_send_actions:
            return

        action = self.auto_loot_manager.next_action()
        if not action:
            return

        try:
            if action["type"] == "open_bundle":
                game_payload = (
                    b"\x24"
                    + struct.pack("<I", int(action["bundle_id"]))
                )
            elif action["type"] == "get_item":
                game_payload = (
                    b"\x26"
                    + struct.pack("<I", int(action["bundle_id"]))
                    + struct.pack("<I", int(action["item_id"]))
                )
            else:
                print("[AUTO LOOT] Bilinmeyen işlem:", action)
                return

            packet_counter = (int(last_counter) + 1) & 0xFFFFFFFF

            elapsed_ms = int((time.monotonic() - seen_at) * 1000)
            tick = (
                int(self._outgoing_transport_tick) + elapsed_ms
            ) & 0xFFFF

            outgoing_header = bytearray(header)
            outgoing_header[1:3] = struct.pack("<H", tick)

            frame = build_outgoing_frame(
                game_payload,
                packet_counter,
                bytes(outgoing_header),
                key_bytes
            )

            socket_id = next(reversed(connections))
            data_b64 = base64.b64encode(frame).decode("ascii")

            command_id = self.tracker_server.enqueue_command(
                "socket_send",
                {
                    "socket_id": socket_id,
                    "data_base64": data_b64
                }
            )

            # Sayaç yalnızca tarayıcıdan komut sonucu geldiğinde ilerletilir.
            self._socket_send_actions[command_id] = {
                "kind": "auto_loot",
                "label": str(action),
                "action": dict(action),
                "packet_counter": packet_counter,
            }

            print(
                "[AUTO LOOT] Gönderim komutu kuyruğa alındı: "
                f"{action} | Komut: {command_id} "
                f"| Sayaç: {packet_counter} | Çerçeve: {len(frame)} bayt"
            )

        except Exception as exc:
            print("[AUTO LOOT] Gönderim hazırlama hatası:", exc)
            if self.auto_loot_manager.pending_action:
                self.auto_loot_manager.pending_since = 0

    def closeEvent(self, event):
        print("[KO_TRACKER] Kapatma islemi baslatildi.")

        if self.capture_service is not None:
            if self.capture_service.isRunning():
                self.capture_service.stop()
                self.capture_service.wait(3000)

        if self.tracker_server is not None:
            self.tracker_server.close()

        print("[KO_TRACKER] Sunucular kapatildi.")
        event.accept()


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("KO_Tracker")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
