(() => {
  "use strict";

  const W = window;
  const E = W.__KO_ENGINE_INSTANCE__;
  const R = E && E.rtenv;
  const H = W.__KO_HUB__ || W.__KO_CAPTURED__;

  const candidateNames = [
    "ko", "session", "game", "gameInstance", "engine", "instance",
    "scene", "sceneTree", "tree", "root", "main", "world",
    "player", "character", "client", "net", "network", "connection",
    "get_tree", "get_node", "get_node_or_null", "call", "callv",
    "get_instance_from_id", "ObjectDB", "Node", "SceneTree"
  ];

  function describeValue(v) {
    if (v === null) return { type: "null" };
    const t = typeof v;
    if (t === "function") {
      let src = "";
      try { src = Function.prototype.toString.call(v).slice(0, 240); } catch (_) {}
      return { type: "function", name: v.name || "", arity: v.length, source: src };
    }
    if (t !== "object") return { type: t, value: String(v).slice(0, 100) };
    let ctor = "";
    try { ctor = v.constructor && v.constructor.name || ""; } catch (_) {}
    let len;
    try { if (Number.isSafeInteger(v.length)) len = v.length; } catch (_) {}
    return { type: "object", ctor, length: len };
  }

  function dataDescriptor(obj, key) {
    try {
      const d = Object.getOwnPropertyDescriptor(obj, key);
      if (!d) return null;
      if (!Object.prototype.hasOwnProperty.call(d, "value")) {
        return { key, accessor: true, getter: !!d.get, setter: !!d.set };
      }
      return { key, ...describeValue(d.value), value: d.value };
    } catch (e) {
      return { key, error: String(e) };
    }
  }

  function inspectShallow(label, obj, maxKeys = 80) {
    if (!obj || (typeof obj !== "object" && typeof obj !== "function")) {
      return { label, present: !!obj, type: typeof obj };
    }
    let keys;
    try {
      keys = Object.keys(obj);
    } catch (e) {
      return { label, present: true, enumerationError: String(e) };
    }
    const rows = [];
    for (const key of keys.slice(0, maxKeys)) {
      const d = dataDescriptor(obj, key);
      if (!d) continue;
      const row = { key, type: d.type || (d.accessor ? "accessor" : "unknown") };
      if (d.ctor) row.ctor = d.ctor;
      if (d.name) row.name = d.name;
      if (d.arity !== undefined) row.arity = d.arity;
      if (d.length !== undefined) row.length = d.length;
      if (d.source) row.source = d.source;
      if (d.accessor) { row.getter = d.getter; row.setter = d.setter; }
      rows.push(row);
    }
    return { label, present: true, keyCount: keys.length, truncated: keys.length > maxKeys, entries: rows };
  }

  function pickData(obj, key) {
    const d = dataDescriptor(obj, key);
    return d && Object.prototype.hasOwnProperty.call(d, "value") ? d.value : undefined;
  }

  const out = {
    timestamp: new Date().toISOString(),
    engineCaptured: !!E,
    runtimeCaptured: !!R,
    hubCaptured: !!H,
    engine: inspectShallow("engine", E, 40),
    runtime: inspectShallow("rtenv", R, 80),
    hub: inspectShallow("hub", H, 80),
    selected: {}
  };

  const ko = pickData(R, "ko");
  const session = pickData(H, "session") || pickData(R, "session") || pickData(ko, "session");
  const socket = pickData(ko, "socket");

  out.selected.ko = inspectShallow("rtenv.ko", ko, 80);
  out.selected.socket = inspectShallow("rtenv.ko.socket", socket, 40);
  out.selected.session = inspectShallow("session", session, 80);

  for (const [label, obj] of [["rtenv", R], ["hub", H], ["ko", ko], ["session", session]]) {
    if (!obj) continue;
    for (const key of candidateNames) {
      const d = dataDescriptor(obj, key);
      if (!d) continue;
      if (!out.selected.candidates) out.selected.candidates = [];
      const row = { owner: label, key, type: d.type || (d.accessor ? "accessor" : "unknown") };
      if (d.name) row.name = d.name;
      if (d.arity !== undefined) row.arity = d.arity;
      if (d.ctor) row.ctor = d.ctor;
      if (d.source) row.source = d.source;
      if (d.accessor) { row.getter = d.getter; row.setter = d.setter; }
      out.selected.candidates.push(row);
    }
  }

  if (socket) {
    const send = pickData(socket, "send");
    out.selected.socketSend = describeValue(send);
  }

  console.log("[KO RUNTIME PROBE - READ ONLY]", out);
  console.log(JSON.stringify(out, (k, v) => {
    if (typeof v === "function") return describeValue(v);
    if (v && typeof v === "object" && v instanceof WebSocket) return "[WebSocket]";
    return v;
  }, 2));
  return out;
})();
