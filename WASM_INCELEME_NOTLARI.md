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


## Parça 003 — `index_wat_part_003.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_003.wat
- İnceleme tarihi: 2026-12-07
- GitHub üzerinden tam içerik alındı; 20.971.497 karakter (yaklaşık 20 MiB).
- Toplam 696.352 satır.
- 2.689 adet WASM fonksiyon tanımı bulundu.
- İlk fonksiyon: `$f4331` (satır 6.780).
- Son fonksiyon: `$f7019` (satır 696.342).
- `$f56560` bu parçada tanımlı değil; `call $f56560` referansı da bulunmadı.
- `$f4423` gövdesinde 5381 (DJB2 başlangıç sabiti) ile birlikte MurmurHash3'te kullanılan `-862048943` ve `461845907` sabitleri görüldü. Bu, fonksiyonun hash hesaplama/karıştırma işi yaptığını güçlü biçimde düşündürüyor; oyun paketi şifrelemesi veya ağ gönderimi olduğuna dair kanıt değildir.
- `$f6242`–`$f6279` aralığında aynı tipe sahip, benzer gövdeli ve `$f632` çağrısı yapan bir fonksiyon ailesi görüldü. Bit düzeyinde işlemler içeriyorlar; işlevleri ve ağ akışıyla ilişkileri henüz belirlenmedi.
- Diğer tarama adayları: `$f5951` (çok sayıda byte/bit dönüşümü), `$f6567` (çeşitli yardımcı fonksiyonlara ve `$f4423`'e çağrılar). Bunların paket/şifreleme akışıyla bağlantısı kanıtlanmış değil.
- Bu parçada açık WebSocket/send/socket/encrypt/decrypt isimleriyle ağ gönderim fonksiyonu tespit edilmedi. WAT sembollerinin optimize edilmiş olması nedeniyle bu tür metin aramalarının negatif sonucu tek başına kesin dışlama değildir.
- Bu parça, doğrudan aranan `$f56560` fonksiyonunu içermiyor; şimdilik hash/yardımcı rutin adayları içeriyor.

### Parça 003 devam notu

Bu dosya tekrar baştan indirilip taranmayacak. İhtiyaç halinde yalnızca `$f4423`, `$f6242`–`$f6279`, `$f5951` ve `$f6567` gövdeleri ile çağrı ilişkileri hedefli incelenecek. Parçalar arası genel çağrı grafiği oluşturulurken bu bulgular kullanılacak.

- **Kanıt:** Tam içerik alındı; satır/fonksiyon sayıları ve fonksiyon aralığı yukarıdaki gibidir; `$f56560` tanımı ve çağrısı bu parçada yoktur.
- **Yorum:** `$f4423` hash hesaplama/karıştırma işleviyle güçlü biçimde ilişkili görünür.
- **Henüz bilinmiyor:** `$f6242`–`$f6279`, `$f5951` ve `$f6567` fonksiyonlarının kesin rolleri; herhangi birinin oyun paketi hazırlama, şifreleme veya gönderim akışında yer alıp almadığı.


## Parça 004 — `index_wat_part_004.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_004.wat
- İnceleme tarihi: 2026-12-07
- GitHub üzerinden tam içerik alındı; 20.971.509 karakter (yaklaşık 20 MiB).
- Toplam 654.436 satır.
- 2.516 WASM fonksiyon tanımı bulundu; ilk tanım `$f7020` (satır 57), son tanım `$f9535` (satır 652.406).
- Fonksiyon kimlikleri bu parçada `$f7020`–`$f9535` aralığında kesintisiz ilerliyor.
- Dosyanın ilk satırları önceki bir fonksiyon gövdesinin ortasından başlıyor; sonu da `$f9535` gövdesinin ortasında kesiliyor. Bu nedenle iki uçtaki gövdeler bu parçada tam değil.
- `$f56560` bu parçada tanımlı değil ve `call $f56560` referansı da bulunmadı.
- Doğrudan `call $fN` taramasında en sık çağrılanlar: `$f357` (1.487), `$f358` (1.230), `$f360` (870), `$f362` (747), `$f359` (704), `$f363` (457), `$f367` (451), `$f364` (416), `$f371` (392), `$f370` (382). Bu hedefler önceki parçalarda da görülen ortak runtime/yardımcı fonksiyonlar; çağrı sıklığı tek başına ağ/şifreleme anlamına gelmez.
- Hedefli gövde incelemesinde `$f7023`, 24 bayt aralıklı üç adet f64 bileşenden oluşan vektörleri uzunluklarına göre normalize ediyor. Bu, matematik/3B vektör yardımcı rutiniyle uyumlu; ağ paketi işlevi olduğuna dair kanıt yok.
- `$f7030` ve `$f7031`, komşu piksel byte değerlerini/kanallarını okuyup eşik ve tablo dönüşümleriyle piksel byte'larını yazan benzer rutinler. Görünen gövdeler görüntü/piksel işleme tarafına işaret ediyor; ağ/şifreleme kanıtı değil.
- Parçada `memory.copy`, `memory.fill`, SIMD (`v128`) ve atomik işlemler mevcut; bunlar genel runtime, bellek ve performans kodlarında da kullanıldığından tek başına kripto veya paket işleme göstergesi sayılmadı.
- Açık WebSocket/socket/send/receive/encrypt/decrypt adları bulunmuyor. WAT fonksiyon isimlerinin anonim olması nedeniyle bu negatif metin taraması ilgili işlevlerin kesinlikle bulunmadığını kanıtlamaz.
- Bu parçada oyun paketi hazırlama, şifreleme/çözme veya `_godot_js_websocket_send` çağrı zinciri kanıtlanmadı.

### Parça 004 devam notu

Bu dosya tekrar baştan indirilmeyecek/taranmayacak. İleride ihtiyaç olursa yalnızca seçilen fonksiyon gövdeleri ve çağrı ilişkileri hedefli incelenecek. Parçalar arası grafik oluşturulurken `$f357`–`$f375` gibi ortak çağrı hedefleri, fonksiyon tanımının bulunduğu parça ile çağrı referansının bulunduğu parçalar birlikte ele alınacak.

- **Kanıt:** Tam dosya alındı; satır/fonksiyon sayıları, fonksiyon aralığı ve `$f56560` yokluğu doğrulandı.
- **Yorum:** `$f7023` vektör normalizasyonu; `$f7030`/`$f7031` piksel/görüntü işleme rutinleriyle uyumlu.
- **Henüz bilinmiyor:** Bu parçadaki diğer anonim fonksiyonların oyun paketi, şifreleme/çözme veya ağ gönderim zincirine katkısı.
