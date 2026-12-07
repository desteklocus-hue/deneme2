# WASM İnceleme Notları

## Parça 001 — `index_wat_part_001.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_001.wat
- İnceleme tarihi: 2026-12-07
- Dosya GitHub üzerinden tam içerik olarak alındı; yaklaşık 20 MiB (21.0 MB ondalık karakter sayısı).
- İçerik: 529.357 satır.
- Bulunan WASM fonksiyon tanımı: 1.959 adet.
- İlk fonksiyon: `$f357`.
- Son fonksiyon: `$f2316`.
- Aralıkta fonksiyon tanımları mevcut: `$f357`–`$f2316` (tanım sayısı 1.959).
- `$f56560` bu parçada bulunmuyor.
- İlk taramada `f56560`, WebSocket, send/socket, encrypt/crypto, opcode/packet gibi metin eşleşmeleri bulunmadı. WASM fonksiyon isimleri ve sembollerinin optimize edilmiş olması nedeniyle metin araması tek başına işlev tespiti için yeterli değil.
- Fonksiyon gövdelerinin çağrı bağlantıları henüz analiz edilmedi. Paket hazırlama, şifreleme veya ağ gönderim zinciri bu parça için henüz kanıtlanmış değil.

## Sonraki inceleme kuralı

Bu parça tekrar baştan indirilip taranmayacak. Devamda bu nottaki kapsam ve bulgular kullanılacak; gerekirse yalnızca belirli fonksiyon gövdeleri veya çağrı ilişkileri hedefli okunacak. Diğer WAT parçaları ayrı ayrı incelendikten sonra fonksiyon/call grafiği parçalar arasında birleştirilecek.

## Kanıt / yorum ayrımı

- **Kanıt:** Dosyanın tam içeriği alındı; satır ve fonksiyon sayıları yukarıdaki gibidir; `$f56560` bu parçada yoktur.
- **Henüz bilinmiyor:** Bu parçadaki fonksiyonların oyun paketi hazırlama, şifreleme veya WebSocket gönderim akışındaki rolleri.
