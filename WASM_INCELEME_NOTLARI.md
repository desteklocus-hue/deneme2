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


## Parça 002 — `index_wat_part_002.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_002.wat
- İnceleme tarihi: 2026-12-07
- GitHub üzerinden tam içerik alındı; 20.971.474 karakter (yaklaşık 20 MiB).
- Toplam 460.279 satır.
- Bu parçada 2.012 adet farklı WASM fonksiyon tanımı görüldü.
- İlk görünen fonksiyon tanımı: `$f2317` (satır 20.508).
- Son görünen fonksiyon tanımı: `$f4330` (satır 459.647).
- Görünen tanım kimlikleri aralığında `$f2370` ve `$f3314` tanımları bu parçada yok. Bu durumun nedeni henüz belirlenmedi; parça sınırlarının fonksiyon gövdelerini kesmesi veya kaynak düzeni ayrıca kontrol edilmeli.
- Dosyanın başı bir fonksiyon gövdesinin ortasından başlıyor; sonu da `$f4330` gövdesinin ortasında kesiliyor. Dolayısıyla iki uçtaki fonksiyonlar bu parçada tam gövde olarak mevcut değil.
- `$f56560` bu parçada yok.
- Metin taramasında `(import`, `(export`, WebSocket/socket, send/receive, encrypt/decrypt, crypto/AES/ChaCha, tcp/http gibi açık isimli göstergeler bulunmadı. Bu, WASM içinde ağ veya kripto işlevi olmadığı anlamına gelmez; semboller optimize edilmiş olabilir ve ilgili işler dolaylı/isimlendirilmemiş fonksiyonlarda olabilir.
- Parça içindeki `call $fN` / `call_indirect` eşleşmelerinden 17.237 doğrudan çağrı satırı ve 2.003 farklı çağrı hedefi çıkarıldı. En sık çağrılan hedefler: `$f357` (1.110), `$f359` (761), `$f362` (744), `$f360` (582), `$f358` (495), `$f361` (462). Bunlar yalnızca çağrı frekanslarıdır; işlevsel anlamları henüz kanıtlanmadı.
- Paket hazırlama, şifreleme veya WebSocket gönderim zinciri bu parça için henüz kanıtlanmış değil.

### Parça 002 devam notu

Bu parça da baştan yeniden indirilmeyecek/taranmayacak. İleride ihtiyaç olursa belirli fonksiyon gövdeleri ve çağrı ilişkileri hedefli incelenecek. Parça 001 ile birlikte fonksiyon/call grafiği oluşturulurken sınırda kesilen gövdeler ve eksik görünen `$f2370` / `$f3314` ayrıca doğrulanacak.

- **Kanıt:** Tam dosya alındı; boyut/satır/fonksiyon/çağrı sayıları ve açık metin taraması yukarıdaki gibidir; `$f56560` yoktur.
- **Henüz bilinmiyor:** Fonksiyonların oyun paketi hazırlama, şifreleme, çözme veya ağ gönderimindeki rolleri.
