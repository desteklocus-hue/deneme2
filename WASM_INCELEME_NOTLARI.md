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


## Parça 005 — `index_wat_part_005.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_005.wat
- İnceleme tarihi: 2026-12-07
- Toplam 709.607 satır.
- 1.944 WASM fonksiyon tanımı; fonksiyon kimliği aralığı `$f9536`–`$f11479`.
- Çağrı frekanslarında önceki parçalarda da görülen ortak yardımcı/rutinin hedefleri (`$f357`, `$f358`, `$f361`, `$f363`) öne çıktı.
- Açık WebSocket, şifreleme, paket veya opcode tanımlayıcısı tespit edilmedi.
- **Sonuç:** Bu parçada oyun paketi hazırlama, şifreleme/çözme veya WebSocket gönderim zinciri kanıtlanmadı.

## Parça 006 — `index_wat_part_006.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_006.wat
- İnceleme tarihi: 2026-12-07
- Boyut: 20.971.478 karakter.
- Toplam 775.461 satır.
- 3.328 WASM fonksiyon tanımı; aralık `$f11480`–`$f14807`.
- Hedefli inceleme için ayrılan fonksiyon adayları: `$f13174`, `$f13906`, `$f14699`, `$f14707`.
- Bu adayların paket işleme, şifreleme, CRC veya WebSocket gönderimiyle bağlantısı doğrulanmadı.
- **Sonuç:** Aday fonksiyonlar daha sonra çağrı grafiğiyle incelenmeli; bu parça tek başına gönderim zincirini kanıtlamıyor.

## Parça 007 — `index_wat_part_007.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_007.wat
- İnceleme tarihi: 2026-12-07
- Boyut: yaklaşık 20 MB.
- Toplam 745.668 satır.
- 3.141 WASM fonksiyon tanımı; aralık `$f14808`–`$f17948`.
- Sık çağrılan hedefler: `$Jf` (3.195), `$f357` (1.027), `$f359` (933), `$f358` (820), `$f362` (570), `$f365` (469).
- Atomik işlemler, `memory.copy` / `memory.fill` ve `call_indirect` kullanımları mevcut. Bunlar tek başına ağ veya kripto işlevi göstermez.
- Doğrudan paket gönderimi, şifreleme veya oyun komutu adayı doğrulanmadı.
- **Sonuç:** Bu parçada gönderim zinciri kanıtlanmadı.

## Parça 008 — `index_wat_part_008.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_008.wat
- İnceleme tarihi: 2026-12-07
- Boyut: 20.971.492 karakter.
- Toplam 672.870 satır.
- 1.476 WASM fonksiyon tanımı; aralık `$f17949`–`$f19424`.
- İncelemede `$f360` çağrıları ve çok sayıda `call_indirect` kullanımı öne çıktı.
- Hedefli inceleme adayları: `$f18020`, `$f18030`, `$f18040`, `$f18084`, `$f18145`.
- Bellek adresleri `4815352` ve `4808560` fonksiyon gövdelerinde görüldü; bu adreslerin oyun ağı/paket gönderimiyle ilişkisi kanıtlanmadı.
- `$f56560` → `$a.Af` bağlantısı ve paket/şifreleme/WebSocket ilişkisi doğrulanmadı.
- **Sonuç:** Bu parçada gönderim zinciri kanıtlanmadı; adaylar sonraki çağrı grafiği incelemesine bırakıldı.

## Parça 009 — `index_wat_part_009.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_009.wat
- İnceleme tarihi: 2026-12-07
- GitHub'dan tam içerik alındı; 20.971.380 karakter.
- Toplam 850.548 satır.
- 1.846 WASM fonksiyon tanımı bulundu. Tanımlar `$f19425` ile başlıyor ve `$f21270` ile bitiyor; kimlik aralığı kesintisiz.
- Dosyanın ilk 51.689 satırı önceki fonksiyon gövdesinin devamı; ilk yeni fonksiyon tanımı `$f19425` satır 51.690'da. Son fonksiyon tanımı `$f21270` satır 850.547'de başlıyor ve dosya hemen ardından bittiği için bu fonksiyonun gövdesi bu parçada yok.
- Çağrı taramasında 52.189 doğrudan `call` satırı, 2.066 farklı doğrudan çağrı hedefi ve 947 `call_indirect` kullanımı bulundu.
- En sık doğrudan çağrılan hedefler: `$Jf` (9.676), `$f357` (8.354), `$f358` (2.907), `$f361` (2.343), `$f363` (1.799), `$f371` (1.693), `$f376` (1.651), `$f377` (1.651), `$f362` (1.330), `$f367` (1.122). Bunlar çağrı frekanslarıdır; tek başına işlevsel anlam veya ağ rolü kanıtlamaz.
- `$f20461` (satır 688.482, 839 karakter) içinde `-862048943`, `461845907`, `-2048144789`, `-1028477387` sabitleri ile XOR, sağa kaydırma ve `i32.rotl 13` işlemleri bulunuyor. Bu sabitler MurmurHash3 ailesindeki karıştırma/avalanche sabitleriyle eşleşir; fonksiyon güçlü biçimde hash/karıştırma adayıdır. Şifreleme veya paket imzalama olarak sınıflandırmak için kanıt yoktur. Bu parçada `$f20461` için doğrudan `call` referansı bulunmadı; dolaylı tablo referansı veya başka parçalardaki çağrı ilişkisi ayrıca incelenmeli.
- `$f20907` (satır 782.106; yaklaşık 62.501 karakter) ve `$f20911` (satır 784.368; yaklaşık 58.780 karakter) çok sayıda SIMD `v128` / `i8x16` işlemi, kaydırma ve XOR içeriyor. Gövdeleri büyük vektör/byte dizileri üzerinde çalışıyor; kesin görevleri bu parçadaki kanıtla belirlenemedi. Kripto veya paket kodu oldukları sonucuna varılmadı.
- `$f20942` (satır 789.538; yaklaşık 40.829 karakter) bit maskeleri, kaydırmalar, döngüler ve sabit bellek tabloları kullanıyor. İşlevsel rolü kesinleştirilmedi; ağ/şifreleme bağlantısı kanıtlanmadı.
- Bu parçada açık `WebSocket`, `socket_send`, `packet`, `payload`, `CRC`, `MSG_DATA`, `send_payload`, `encrypt` veya `decrypt` tanımlayıcısı bulunmadı. Toplam 227 XOR komutu görülmesi tek başına kriptografi kanıtı değildir.
- **Sonuç:** Parça 009'da hash/karıştırma adayı `$f20461` somut olarak ayrıştırıldı. Ancak oyun paketi hazırlama, şifreleme/çözme veya WebSocket gönderim zinciri bu parçada da kanıtlanmadı.

### Parça 009 devam notu

Bu dosya tekrar baştan taranmayacak. Öncelikli hedefli inceleme adayları `$f20461` (hash/karıştırma), `$f20907`, `$f20911` ve `$f20942` olarak kaydedildi. Özellikle `$f20461` için diğer WAT parçalarındaki çağıranlar ve dolaylı fonksiyon tablosu referansları araştırılmalı. Bu adayların hiçbiri şimdilik oyun ağına veya paket gönderimine bağlanmış değildir.

- **Kanıt:** Tam dosya içeriği, satır sayısı, fonksiyon tanımları, çağrı sayıları ve yukarıda belirtilen fonksiyon gövdeleri tarandı.
- **Yorum:** `$f20461` MurmurHash3 ailesiyle uyumlu hash/karıştırma adayıdır.
- **Henüz bilinmiyor:** SIMD ağırlıklı adayların kesin görevleri ve bu fonksiyonların diğer parçalardaki çağrı/tablo ilişkileri; oyun paketi veya ağ gönderim zincirine katkıları.

## Parça 010 — `index_wat_part_010.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_010.wat
- İnceleme tarihi: 2026-12-07
- Bu aşamadaki inceleme dosyanın tamamına değil, GitHub üzerinden alınan ilk bölümlere dayanıyor (1–1.250 satır aralığından parçalı okumalar). Bu nedenle aşağıdaki notlar **kısmi gövde incelemesi** olarak değerlendirilmelidir; dosyanın toplam satır/fonksiyon sayısı veya tam kapsamlı tarama sonucu değildir.
- İlk bölümdeki fonksiyon gövdesi, devam eden parçada kapanıp ardından `$f21271` başladığı için `$f21270` olarak eşleştirildi. Başlangıçtaki fonksiyon başlığı bu alıntıda doğrudan doğrulanamadığından bu eşleştirme kesin değil.
- `$f21270` olarak eşleştirilen gövdede nesne alanlarına 332, 336, 348 ve 356 byte ofsetlerinden erişimler, giriş/pointer kontrolleri ve 12 byte adımlı kayıt taraması (`i32.const 12`, `i32.mul`) görülüyor. Birden fazla yardımcı fonksiyon çağrısı ve atomik işlemler de mevcut. Bu bulgular kayıt/nesne yönetimiyle uyumlu olabilir; gerçek veri türü ve işlevi henüz belirlenmedi.
- `$f21271`, `$f396` çağrısında `p0 + 316` adresini ve `p1` parametresini kullanıyor. Devamında pointer üzerinden erişim, `$f360` çağrısı ve 24 byte ofsetli adres üzerinde `i64.atomic.rmw.sub` işlemi var; koşullu olarak `$Jf` de çağrılıyor. Bu, referans/nesne yaşam döngüsü veya bırakma işlemiyle uyumlu bir örüntü; kesin anlamı bilinmiyor.
- `$f21272`, `$f362` üzerinden 48 byte ayırıyor; alanları ve atomik/başlangıç değerlerini kurup girişten gelen bazı değerleri kopyalıyor, ardından `$f531` ve `$f565` çağrılarını yapıyor. Gözlenen davranış 48 byte'lık bir nesne/kayıt oluşturma ve başlatma rutinine benziyor; türü ve kullanım amacı doğrulanmadı.
- `$f21273`, `f64.const 3.14159`, kayan nokta işlemleri, `$f853` / `$f900` çağrıları ve SIMD vektör işlemleri içeriyor; sinüs/kosinüs benzeri sayısal değerler hesaplayıp dizi/alanlara yazıyor. Matematiksel dönüşüm rutini olması olasıdır. Görünen kod, ağ veya paket işlevi olduğunu göstermiyor.
- `$f21274`, `p0 + 316` üzerinden nesne doğrulaması yapıyor; `$f647` (47 sabitiyle), `$f9861`, `$f2329`, `$f372`, `$f5571`, `$f437` ve dolaylı tablo çağrısı içeriyor. Hata dallarında `$f364` çağrıları 1304, 1305 ve 1306 değerleriyle yapılıyor. İşlevsel anlamı bu kesitten belirlenemedi.
- `$f21275`, çok sayıda alanı sıfırlayıp/sabitlerle başlatarak bir nesne durumu kuruyor; 268 ofsetinde 39 byte temizleme, 180 ofsetinde byte değerini 1 yapma ve `$f362` ile 264 byte ayırma görülüyor. Ardından `$f465`, dolaylı tablo çağrıları, `$f402` ve `$f365` kullanılıyor. Yapı bir kurucu/nesne başlatma rutinine benziyor; sınıf/tür ve görev henüz bilinmiyor.
- Bu kısmi incelemede paket/opcode ayrıştırma, şifreleme/çözme veya WebSocket gönderim işlevi olduğunu kanıtlayan bir bulgu elde edilmedi. Bellek ofsetleri, atomikler, SIMD ve dolaylı çağrılar tek başına ağ/kripto işlevi göstermez.
- **Sonuç:** Parça 010'un incelenen ilk kesiti ağırlıklı olarak nesne/kayıt yönetimi, başlatma ve sayısal işlem örüntüleri gösteriyor. Oyun paketi hazırlama, şifreleme/çözme veya WebSocket gönderim zinciri bu kesitte kanıtlanmadı.

### Parça 010 devam notu

Bu not, dosyanın tamamının incelendiği anlamına gelmez. Devamında dosyanın geri kalanından hedefli bölümler okunmalı; özellikle `$f21270`–`$f21275` için çağıranlar, çağrı hedefleri ve dolaylı fonksiyon tablosu bağlantıları araştırılmalı. Ağ/paket rolü ancak bu bağlantılar veya doğrudan veri akışı kanıtıyla kurulmalı.

- **Kanıt:** Yukarıda belirtilen ilk 1.250 satır içindeki parçalı alıntılarda alan ofsetleri, 12 byte kayıt adımı, bellek ayırma/başlatma örüntüleri, atomik/SIMD işlemleri ve belirtilen yardımcı çağrılar gözlendi.
- **Yorum:** `$f21272` ve `$f21275` nesne oluşturma/başlatma; `$f21273` sayısal/trigonometrik hesaplama; `$f21271` referans/yaşam döngüsü yönetimiyle uyumlu görünüyor. Bunlar örüntü temelli yorumlardır, kesin sembol anlamları değildir.
- **Henüz bilinmiyor:** Dosyanın geri kalanındaki işlevler, bu fonksiyonların gerçek tür/amaçları ve herhangi birinin oyun paketi, şifreleme/çözme veya ağ gönderim zincirine bağlanıp bağlanmadığı.


## Parça 011 — `index_wat_part_011.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_011.wat
- İnceleme tarihi: 2026-12-07
- GitHub üzerinden tam dosya içeriği alındı; blob SHA: `1abda761a58b113fc3dd1ead1d6bc53657368469`.
- Dosya boyutu: 20,971,497 karakter; 1 satır.
- 1,134 WASM fonksiyon tanımı bulundu. Tanımlar `$f23470` ile başlıyor ve `$f24603` ile bitiyor; tanım kimlikleri bu aralıkta kesintisiz.
- Dosyanın ilk fonksiyon tanımı satır 1'de başlıyor; öncesindeki yaklaşık 168 satır, önceki parçadan devam eden bir fonksiyon gövdesi. Dosyanın sonunda `$f24603` tanımı başlıyor ancak dosya bu gövde tamamlanmadan bitiyor. Dolayısıyla iki sınırdaki fonksiyonun gövdesi bu dosyada tam değil.
- Doğrudan `call $fN` / `call $Jf` biçiminde 48,210 çağrı satırı ve 2,225 farklı doğrudan çağrı hedefi sayıldı; ayrıca 1,175 `call_indirect` kullanımı var.
- En sık doğrudan çağrılan hedefler: $Jf (7,729), $f357 (5,340), $f358 (3,556), $f363 (2,930), $f361 (2,191), $f362 (1,704), $f359 (1,428), $f367 (1,354), $f370 (1,058), $f360 (1,057). Bunlar yalnızca çağrı frekanslarıdır; tek başına işlevsel anlam veya ağ rolü göstermez.
- En büyük iki fonksiyon gövdesi `$f24404` (satır 207.644; yaklaşık 3.369.097 karakter; 764 SIMD `v128` komutu) ve `$f24450` (satır 266.285; yaklaşık 3.141.966 karakter; 1.114 SIMD `v128` komutu). Bu gövdeler yoğun vektör/SIMD işlemleri ve çok sayıda yardımcı çağrı içeriyor. Yalnızca bu örüntüden görevlerini kesin sınıflandırmak mümkün değil; kripto, paket veya ağ işlevi oldukları sonucuna varılmadı.
- Diğer büyük gövdeler arasında `$f24575` (satır 597.042; yaklaşık 965.392 karakter; 2.972 doğrudan çağrı) ve `$f24537` (satır 498.295; yaklaşık 759.613 karakter; 2.410 doğrudan çağrı) bulunuyor. Bunlar hedefli inceleme için aday olarak ayrıldı; rolleri henüz belirlenmedi.
- Açık metin taramasında `WebSocket`, `socket`, `encrypt`, `decrypt`, `crypto`, `packet`, `payload`, `send`, `receive`, `crc`, `GodotWebSocket` ve `_godot_js_websocket_send` eşleşmesi bulunmadı. Bu, sembolleri anonimleştirilmiş WASM'de ağ/kripto işlevlerinin kesinlikle bulunmadığını kanıtlamaz.
- `memory.copy` 67, `memory.fill` 38, `v128` ailesi 5.579 ve `i8x16` 5 kez görüldü. Bu komutlar genel veri işleme/SIMD kodlarında da bulunabildiğinden tek başına ağ veya şifreleme göstergesi sayılmadı.
- Önceki incelemelerde izlenen `$f56560` ve `$f20461` bu parçada ne tanımlanıyor ne de metin olarak referans ediliyor.
- **Sonuç:** Parça 011, çok sayıda fonksiyon ve özellikle büyük SIMD ağırlıklı gövdeler içeriyor. Bu parçada oyun paketi hazırlama, şifreleme/çözme veya WebSocket gönderim zinciri kanıtlanmadı. `$f24404`, `$f24450`, `$f24575` ve `$f24537` yalnızca sonraki hedefli inceleme adaylarıdır.

### Parça 011 devam notu

Bu dosya yeniden baştan taranmayacak. Öncelik, büyük gövdeler `$f24404` ve `$f24450` içindeki veri akışını ve çağrı hedeflerini; ayrıca `$f24575` / `$f24537` fonksiyonlarının çağıranlarını hedefli incelemek. Özellikle bu fonksiyonların WASM import/export noktalarına veya bilinen istemci WebSocket köprüsüne bağlandığı gösterilmeden ağ/paket rolü atfedilmeyecek. Parça 010'un önceki notu yalnızca ilk 1.250 satırın kısmi incelemesidir; bu bölüm 010'un tamamı hakkında sonuç olarak kullanılmamalıdır.

- **Kanıt:** Tam dosyanın GitHub içeriği alındı; boyut, satır, fonksiyon tanımı, çağrı ve SIMD sayıları hesaplandı; sınırdaki eksik gövdeler belirlendi.
- **Yorum:** `$f24404` ve `$f24450` büyük SIMD/veri işleme adaylarıdır; kesin görevleri henüz bilinmiyor.
- **Henüz bilinmiyor:** Büyük adayların gerçek işlevleri, çağrı zincirleri ve oyun paketinin hazırlanması/şifrelenmesi/iletilmesiyle ilişkileri.

## Parça 012 — `index_wat_part_012.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_012.wat
- İnceleme tarihi: 2026-12-07
- GitHub üzerinden tam dosya içeriği alındı; blob SHA: `739178478218ed35806f07c52b03b585f69d57ca`.
- Dosya boyutu: 20,971,519 karakter; satır sayısı: 852,854.
- 433 WASM fonksiyon tanımı bulundu; ilk tanım `$f24604`, son tanım `$f25036`. Tanım aralığı bu parçada kesintisiz.
- İlk fonksiyon tanımından önceki yaklaşık 110 bin karakter, önceki parçadan devam eden bir fonksiyon gövdesidir. Son fonksiyon `$f25036` dosya sonunda tamamlanmadan kesilir; bu nedenle iki sınırdaki gövdeler bu dosyada tam değildir.
- Doğrudan `call $...` biçiminde 59,191 çağrı ve 2,042 farklı çağrı hedefi sayıldı; ayrıca 787 `call_indirect` kullanımı bulundu.
- En sık doğrudan çağrılan hedefler: `$Jf` (10,861), `$f357` (9,538), `$f358` (4,516), `$f361` (4,111), `$f363` (4,078), `$f362` (1,673), `$f367` (1,663), `$f370` (1,657), `$f381` (1,456), `$f374` (1,007). Bu sayılar çağrı sıklığıdır; hedeflerin ağ/kripto rolünü tek başına göstermez.
- Açık metin taramasında `WebSocket`, `socket`, `encrypt`, `decrypt`, `crypto`, `packet`, `payload`, `send`, `receive`, `crc`, `GodotWebSocket` ve `_godot_js_websocket_send` eşleşmesi bulunmadı. Anonimleştirilmiş WASM sembolleri nedeniyle bu negatif arama sonucu ilgili işlevlerin kesinlikle bulunmadığını kanıtlamaz.
- `$f24875` (yaklaşık 2,832,401 karakter) bu parçanın en büyük fonksiyon gövdesidir. İçinde 2,064 doğrudan çağrı, 418 `v128` komutu, 50 XOR komutu, 88 `memory.copy` ve 17 `memory.fill` bulunuyor. Gövde 440 ve 6,064 byte gibi büyüklüklerde bellek temizleme/kopyalama işlemleri ile çok sayıda yapı alanı erişimi içeriyor. Büyük veri/bellek işleme rutini olduğu söylenebilir; yalnızca bu bulgularla paket hazırlama, şifreleme veya ağ gönderimi olarak sınıflandırılamaz. Bu parçada doğrudan `call $f24875` referansı bulunmadı; dolaylı tablo kullanımı veya diğer parçalardaki çağıranlar ayrıca araştırılmalı.
- `$f24876` (22,470 karakter) byte alanları üzerinde `i32.xor`, `i32.and`, `i32.store8`, `memory.copy` ve `i32.rotl 24` kullanıyor. Döngü ve koşullu byte dönüşümleri içeriyor. Bu, byte düzeyinde bir veri dönüştürme/işleme rutini olabileceğini düşündürür; ancak bir şifreleme algoritması olduğunu kanıtlayan blok yapısı, anahtar akışı veya bilinen algoritma imzası bu incelemede belirlenmedi. Bu parçada doğrudan çağrı referansı bulunmadı.
- `$f24912` (7,290 karakter), iki adet 64 bit alan üzerinde tekrarlanan XOR/kaydırma/çarpma karıştırması yapıyor. Görülen sabitler arasında 18, 31, 21, 11, 65 ve 22 bitlik kaydırmalar ile 21 ve 65 çarpanları var. Bu yapı hash/bit karıştırma adayıdır; standart bir algoritmayla kesin eşleştirme yapılmadı. Bu parçada iki doğrudan çağrı referansı bulundu. Oyun paketleriyle ilişkisi henüz belirlenmedi.
- `$f24964` (94,134 karakter) 86 SIMD `v128` işlemi, 8 adet `i32.xor`, bir `i32.rotl`, 12 `memory.copy` ve çeşitli kayan nokta (`f64.load`) alan erişimleri içeriyor. Gövdede çok sayıda kayan nokta alanı ve yardımcı çağrı bulunuyor; karma bir nesne/veri işleme rutini olabilir. Bu kesitten ağ veya kripto rolü çıkarılamaz. Bu parçada iki doğrudan çağrı referansı bulundu.
- `$f25012` çok sayıda kayan nokta/bit alanı dönüşümü ve koşul içeriyor; görünen sabitler ve kayan nokta işlemleri nedeniyle grafiksel/sayısal veri işleme olasılığı var, ancak kesin rolü belirlenmedi.
- `$f25032` başlangıcında durum bayrakları, atomik erişimler ve önceki parçalarda da görülen yardımcı çağrılar var; tek başına paket veya gönderim işlevi göstermiyor.
- Dosya genelinde 126 `memory.copy`, 59 `memory.fill`, 3,994 `v128`, 58 `i32.xor`, 49 `i64.xor` ve 2 `i32.rotl` komutu sayıldı. Bu komutların varlığı tek başına kriptografi kanıtı değildir.
- **Sonuç:** Parça 012'de byte düzeyinde dönüşüm adayı `$f24876` ve 64 bit hash/karıştırma adayı `$f24912` diğerlerinden ayrışıyor. Büyük `$f24875` fonksiyonu bellek/veri işleme açısından önemli bir inceleme adayı. Ancak bu fonksiyonların oyun paketi oluşturma, şifreleme/çözme veya WebSocket gönderim zincirine bağlandığı henüz kanıtlanmadı.

### Parça 012 devam notu

Öncelikli hedefli inceleme sırası:
1. `$f24876`: byte dönüşümünün girdi/çıktı tamponlarını, döngüdeki XOR/rotasyonun hangi veriye uygulandığını ve çağrı/tablo bağlantılarını belirle.
2. `$f24912`: hash/karıştırma işleminin girdilerini, çıktısını ve çağıranlarını izle; oyun paketindeki alanlarla bağlantısı gösterilmeden paket checksum/hash'i olarak adlandırma.
3. `$f24875`: 440/6,064 byte kopyalama-temizleme örüntülerini ve özellikle `$f25361` gibi bu parçada tanımlanmayan çağrı hedeflerini incele; büyük gövdeyi doğrudan ağ işlevi varsayma.
4. Bu fonksiyonları WASM import/export ve fonksiyon tablosu üzerinden, daha önce tarayıcı tarafında gözlenen WebSocket gönderim köprüsüne kadar veri akışıyla bağla.

- **Kanıt:** Tam dosya alındı; dosya boyutu, satır sayısı, fonksiyon tanımları, çağrı sayıları, ana komut sayımları ve belirtilen aday gövdeler tarandı.
- **Yorum:** `$f24876` byte düzeyinde dönüşüm; `$f24912` hash/karıştırma; `$f24875` büyük ölçekli bellek/veri işleme adayıdır.
- **Henüz bilinmiyor:** Bu fonksiyonların gerçek uygulama rolleri, çağrı/tablo ilişkileri ve oyun paketi hazırlama, şifreleme/çözme veya ağ gönderim zincirine katkıları.



## Parça 013 — `index_wat_part_013.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_013.wat
- İnceleme tarihi: 2026-12-07
- GitHub `main` dalından tam dosya içeriği alındı; blob SHA: `6b201b4a7ce235d37139825c294b324b975115c6`.
- Dosya boyutu: 20.971.511 karakter; 528.227 satır.
- 1.167 WASM fonksiyon tanımı bulundu; ilk tanım `$f25037` (satır 1.769), son tanım `$f26205` (satır 527.835). Fonksiyon kimlikleri `$f25037`–`$f26205` aralığında kesintisiz.
- Dosyanın ilk 1.768 satırı önceki parçadan devam eden bir fonksiyon gövdesidir. Son fonksiyon `$f26205` dosya sonunda tamamlanmadan kesilir; bu iki sınırın gövdeleri bu parçada tam değildir.
- Doğrudan `call $...` biçiminde 25,043 çağrı ve 1,962 farklı doğrudan çağrı hedefi sayıldı; ayrıca 763 `call_indirect` kullanımı bulundu.
- En sık doğrudan çağrılan hedefler: `$Jf` (3.938), `$f357` (2.847), `$f358` (1.081), `$f361` (802), `$f367` (792), `$f363` (725), `$f362` (654), `$f371` (417), `$f376` (407), `$f377` (407). Bunlar çağrı frekanslarıdır; tek başına işlevsel anlam veya ağ rolü göstermez.
- Dosya genelinde 424 `i32.xor`, 74 `i64.xor`, 41 `rotl`, 269 `memory.copy`, 303 `memory.fill`, 2449 `v128` ailesi ve 103 `i8x16` komutu sayıldı. Bu komutların varlığı tek başına şifreleme kanıtı değildir.
- `$f25038` (satır 1.817; yaklaşık 141.871 karakter) iki parametreli bir rutin. İçinde veri başlığı/alan kontrolleri, `0x6246` ve `0x78` sabitleriyle byte imza kontrolü ve `0x7feb352d` (2.146.121.005) ile `0x846ca68b` (işaretli gösterimle -2.073.254.261) sabitlerini kullanan XOR-kaydırma-çarpma karıştırması görülüyor. Bu iki sabit ve işlem dizisi 32 bit hash finalizer/avalanche örüntüsüyle uyumludur. Fonksiyonun bütünü veri doğrulama/işleme akışı içeriyor; hash alt işleminin tam olarak hangi veriyi doğruladığı ve üst seviye kullanım amacı bu parçadan kesinleşmiyor. Şifreleme olarak sınıflandırılmadı.
- `$f25626` (satır 253.582; yaklaşık 448.047 karakter) altı `i64.xor` içeriyor; sabit 64 bit değerlerle yüklenen alanları karşılaştıran kontroller mevcut. Bu, sabit imza/kalıp doğrulama veya veri kontrolüyle uyumlu olabilir; şifreleme ya da paket kodu olduğu kanıtlanmadı.
- `$f25627` (satır 261.298; yaklaşık 378.590 karakter), `$f25630` (satır 268.303; yaklaşık 181.417 karakter) ve `$f25655` (satır 281.743; yaklaşık 277.726 karakter) XOR, bellek kopyalama ve alan dönüşümleri içeriyor. XOR kullanımları çoğunlukla maskeleme, işaret/alan dönüştürme veya bit düzeyinde kontrol örüntülerinde; tek başına kriptografik algoritma göstergesi değil.
- `$f25658` (satır 285.431; yaklaşık 7.000.718 karakter) parçanın en büyük fonksiyon gövdesi. 37 doğrudan çağrı, 40 `i32.xor`, 11 `memory.copy` ve 1 `memory.fill` içeriyor; `rotl` örüntüsü görülmedi. Gövde çok büyük ve karmaşık olmakla birlikte bu sayımlar, XOR'ların anahtar akışı/şifreleme döngüsü oluşturduğunu göstermiyor. İşlevsel rolü belirlenmedi; yalnızca boyutundan hareketle ağ veya kripto adayı olarak sınıflandırılmamalı.
- `$f25801` (satır 359.358; yaklaşık 995.807 karakter) 418 doğrudan çağrı, 13 `i32.xor`, 14 `memory.copy` ve 39 `memory.fill` içeriyor. XOR örneklerinin bir kısmı işaret/maske ve sınır kontrolleri biçiminde. Paket veya şifreleme işlevi olduğu gösterilmedi.
- `$f26062` (satır 478.448; yaklaşık 332.396 karakter) 1.500 doğrudan çağrı içeriyor; çok sayıda yardımcı çağrı nedeniyle hedefli çağrı grafiği incelemesi için ayrılabilir. Bu parçada doğrudan ağ/şifreleme rolü kanıtlanmadı.
- Bu parçada açık metin taramasında `WebSocket`, `socket`, `encrypt`, `decrypt`, `crypto`, `packet`, `payload`, `send`, `receive`, `crc`, `GodotWebSocket` veya `_godot_js_websocket_send` tanımlayıcıları bulunmadı. Sembolleri anonimleştirilmiş WASM'de bu negatif arama, ağ/kripto işlevlerinin kesinlikle bulunmadığını kanıtlamaz.
- Önceki parçada incelenen `$f24875`, `$f24876`, `$f24912`, `$f24964`, `$f25012` ve `$f25032` için bu parçada doğrudan `call` referansı bulunmadı. Bu sonuç yalnızca bu dosyanın metinsel doğrudan çağrılarını kapsar; dolaylı tablo bağlantılarını veya diğer parçalardaki çağıranları dışlamaz.
- **Sonuç:** Parça 013'te en somut ayırt edilebilir örüntü, `$f25038` içindeki bilinen 32 bit hash karıştırma sabitleridir; bu bulgu şifreleme değil hash/karıştırma yönündedir. `$f25658` gibi çok büyük gövdeler ve XOR/SIMD kullanan diğer rutinler için ağ, paket hazırlama veya şifreleme bağlantısı kurulamadı. Bu parçada da oyun paketinin şifrelenmesi ya da WebSocket'e gönderilmesi kanıtlanmadı.

### Parça 013 devam notu

Öncelikli hedefli inceleme sırası:
1. `$f25038`: hash karıştırmasının girdi/çıktı alanlarını ve çağıranlarını incele; `0x6246 0x78` imza kontrolünün hangi veri türüne ait olduğunu belirle.
2. `$f25626`: sabit 64 bit XOR karşılaştırmalarının doğruladığı veri imzasını/kalıbını belirle.
3. `$f25658`: 7 MB'lık gövdeyi baştan sona tekrar taramak yerine, 40 XOR noktasının çevresindeki veri akışını ve `$f3282`, `$f8517`, `$f10827`, `$f15035` çağrı ilişkilerini hedefli incele.
4. `$f26062`: 1.500 doğrudan çağrının hedeflerini ve üst çağıranlarını çıkar; yalnızca ağ köprüsüne veri akışı kurulursa gönderim zinciri adayı olarak ilerlet.
5. Önceki parçalarda bulunan adaylarla birlikte WASM import/export ve fonksiyon tablosu ilişkisini takip et; isim benzerliği veya opcode sayımıyla sonuç çıkarma.

- **Kanıt:** Tam dosya alındı; boyut, satır sayısı, fonksiyon tanımları, çağrı hedefleri, dolaylı çağrı ve komut sayımları hesaplandı; belirtilen fonksiyon gövdeleri hedefli olarak incelendi.
- **Yorum:** `$f25038` içinde hash finalizer ile uyumlu bir karıştırma adımı bulunuyor; `$f25626` sabit veri kalıbı doğrulama adayı; diğer büyük gövdelerin görevleri belirsiz.
- **Henüz bilinmiyor:** Adayların diğer parçalardaki çağıranları ve dolaylı tablo hedefleri; hash'in gerçek üst seviye amacı; WASM'nin oyun paketini oluşturan, şifreleyen ve WebSocket'e veren gerçek fonksiyon zinciri.


## Parça 014 — `index_wat_part_014.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_014.wat
- İnceleme tarihi: 2026-12-07
- GitHub `main` dalından tam dosya içeriği alındı; blob SHA: `2e3f69d957b44fe4cb0c50e9a32b4dbabeb6656e`.
- Dosya boyutu: 20.971.514 karakter; satır sayısı: 724.902.
- 3.522 WASM fonksiyon tanımı bulundu. İlk tanım `$f26206`, son tanım `$f29734`. Tanım kimliklerinde altı boşluk aralığı görüldü: `$f28253`, `$f28489`, `$f28498`, `$f28502`, `$f28511` ve `$f28525` bu dosyada tanımlı değil. Bu eksiklerin nedeni bu parçadan belirlenemedi.
- İlk fonksiyon tanımından önce 1.743 karakterlik bir devam bölümü var. Son fonksiyon `$f29734` dosya sonunda tamamlanmadan kesiliyor; bu nedenle dosyanın iki sınırında tam fonksiyon gövdeleri bulunmuyor.
- Doğrudan `call $...` biçiminde 13.609 çağrı satırı ve 2.052 farklı çağrı hedefi sayıldı; ayrıca 4.310 `call_indirect` kullanımı var.
- En sık doğrudan çağrılan hedefler: `$Jf` (1.081), `$f364` (881), `$f373` (773), `$f359` (347), `$f366` (311), `$f383` (282), `$f358` (251), `$f369` (214), `$f362` (205), `$f415` (196). Frekanslar tek başına bu hedeflerin görevini veya ağ/kripto rolünü kanıtlamaz.
- Dosya genelinde 753 adet `i32.xor` / `i64.xor` toplamı, 330 adet `i32.rotl` / `i64.rotl`, 435 `memory.copy`, 426 `memory.fill` komutu sayıldı. Bu komutlar genel veri işleme ve hash uygulamalarında da görülebildiğinden tek başına şifreleme göstergesi değildir.
- Açık metin taramasında `WebSocket`, `socket`, `encrypt`, `decrypt`, `crypto`, `packet`, `payload`, `send`, `receive`, `crc`, `GodotWebSocket` ve `_godot_js_websocket_send` eşleşmesi bulunmadı. Sembolleri anonimleştirilmiş WASM'de bu negatif sonuç ağ/kripto işlevlerinin bulunmadığını kanıtlamaz.

### Önemli aday: `$f26232` — RIPEMD-160 sıkıştırma işleviyle güçlü eşleşme

- Fonksiyon gövdesi 52.235 karakter. İki parametre alıyor; `p1` üzerinden 0–60 byte ofsetlerine karşılık gelen 16 adet 32-bit sözcük okunuyor. Sonuç/state sözcükleri `p0` üzerindeki 8, 12, 16, 20 ve 24 byte ofsetlerine yazılıyor.
- Gövdede 318 `i32.xor`, 318 `i32.rotl` ve 588 `i32.add` işlemi sayıldı. Tekrarlanan beş sözcüklü durum güncellemeleri ve paralel karıştırma örüntüsü, RIPEMD-160 sıkıştırma adımıyla uyumlu.
- Sabitler arasında `0x5A827999` (1.518.500.249), `0x6ED9EBA1` (1.859.775.393), `0x50A28BE6` (1.352.829.926), `0x5C4DD124` (1.548.603.684), `0x6D703EF3` (1.836.072.691) ve `0x7A6D76E9` (2.053.994.217) bulunuyor. Ayrıca RIPEMD-160'ın negatif sabitlerinin çıkarma biçiminde temsil edilmesiyle uyumlu sabit/işlem örüntüleri görülüyor.
- Bu yapısal ve sabit eşleşmeleri nedeniyle `$f26232`, RIPEMD-160 compression transform adayı olarak yüksek güvenle sınıflandırıldı. Bu, hash/digest hesaplama işidir; paket şifreleme veya şifre çözme kanıtı değildir.
- Bu parçada `call $f26232` biçiminde doğrudan çağrı bulunmadı. Fonksiyon gövdesinde bir `call_indirect` var; bunun hedefi ve fonksiyonun gerçek çağrı noktaları henüz çözümlenmedi. Bu nedenle RIPEMD-160 işlevinin oyun paketleri, oturum doğrulaması veya başka bir istemci alt sistemi tarafından kullanıldığı henüz söylenemez.

### Diğer hedefli gözlem: `$f29392`

- `$f29392` yaklaşık 45.803 karakterlik bir fonksiyon; 31 `i32.xor`, 4 `i32.rotl`, 46 `i32.mul`, 9 döngü ve 49 koşullu dallanma içeriyor.
- Nesne alanları ve bayrak kontrolleri, byte erişimleri ve yardımcı çağrılar da bulunuyor. Bu karışık örüntüden tek başına hash, şifreleme veya paket işlevi sonucu çıkarılamadı; rolü belirsiz aday olarak bırakıldı.

### Parça 014 sonucu ve devam

- **Sonuç:** Bu parçada önceki bölümlere kıyasla daha somut bir kriptografik yapı tespit edildi: `$f26232` RIPEMD-160 sıkıştırma fonksiyonuyla güçlü biçimde eşleşiyor. Bu bulgu hash algoritmasının WASM içinde bulunduğunu destekler; ancak oyun paketinin şifrelenmesiyle aynı şey değildir. Paket gönderim zincirine veya paket içeriğine veri akışı bağlantısı henüz kurulmadı.
- **Kanıt:** Tam dosya alındı; dosya boyutu, satır/fonksiyon sayıları, çağrı ve opcode sayımları çıkarıldı; `$f26232` gövdesi ve sabitleri hedefli incelendi.
- **Yorum:** `$f26232` RIPEMD-160 compression transform ile güçlü biçimde eşleşir. `$f29392` için görev sınıflandırması yapılmadı.
- **Henüz bilinmiyor:** `$f26232` fonksiyonunun gerçek çağıranları, dolaylı tablo hedefi ve çıktısının hangi üst seviye işlemde kullanıldığı; hash'in ağ paketleriyle ilişkisi; gerçek paket şifreleme/çözme fonksiyonunun yeri.
- **Sonraki adım:** `$f26232` için fonksiyon tablosu/indirect-call hedefini ve tüm parçalardaki çağıranlarını araştır; hash çıktısının hangi veriye uygulandığını doğrula. Hash işlevini paket şifreleme işlevi olarak etiketleme. Paralelde WASM'nin import/export ve tarayıcı WebSocket köprüsüne giden veri akışını izlemeye devam et.

## Parça 015 — `index_wat_part_015.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_015.wat
- İnceleme tarihi: 2026-12-07
- GitHub `main` dalından tam dosya içeriği alındı; blob SHA: `e718d5e6585825a3ce083455f07b16898f0311cf`.
- Dosya boyutu: 20.971.496 karakter; satır sayısı: 924.489.
- 3.954 WASM fonksiyon tanımı bulundu. İlk tanım `$f29735` (satır 1.120), son tanım `$f33688` (satır 907.575). Bu parçada tanım numaraları `$f29735`–`$f33688` aralığında kesintisiz.
- Doğrudan `call $...` biçiminde 20.296 çağrı satırı ve 914 farklı çağrı hedefi sayıldı; ayrıca 842 `call_indirect` kullanımı bulundu.
- En sık doğrudan çağrılan hedefler: `$Jf` (2.955), `$f359` (2.283), `$f360` (1.513), `$f357` (997), `$f361` (944), `$f358` (659), `$f364` (476), `$f384` (468), `$f382` (361), `$f362` (327). Bu sayılar çağrı sıklığıdır; hedeflerin işlevini veya ağ/kripto rolünü tek başına kanıtlamaz.
- Dosya genelinde 327 `i32.xor`, 27 `i64.xor`, 178 `memory.copy`, 53 `memory.fill` ve 842 `call_indirect` komutu sayıldı. XOR ve bellek kopyalama kullanımları tek başına şifreleme/paket işleme göstergesi değildir.
- Açık metin taramasında `WebSocket`, `socket`, `encrypt`, `decrypt`, `crypto`, `packet`, `payload`, `GodotWebSocket`, `_godot_js_websocket_send`, `$a.Af` veya `$f56560` eşleşmesi bulunmadı. Bu parça kesitinde `$f56560` tanımı veya doğrudan çağrısı yoktur. Anonim WASM sembolleri nedeniyle negatif metin araması ağ/kripto işlevlerinin kesinlikle bulunmadığını kanıtlamaz.
- `$f7421` için bu parçada bir doğrudan çağrı bulundu: çağıran `$f30703` (satır 134.590). Çağrıdan önce dört parametre, `i32.wrap_i64` ile dönüştürülen bir değer ve çıktı tamponu benzeri yerel alanlar aktarılıyor; çağrıdan sonra sonuç alanları başka bir adrese kopyalanıyor. Bu, `$f7421`'in bu kullanım bağlamını gösterir; tek başına oyun paketi gönderimi veya şifreleme kanıtı değildir.
- `$f30655` (satır 131.160; yaklaşık 8.704 karakter) bir kayıt/öğe tablosundan 44 byte adımlı girdiler okuyor. Byte alanlarından türetilen değerler üzerinde `-862048943`, `461845907`, `-2048144789`, `-1028477387` sabitlerini; XOR, kaydırma, çarpma ve `i32.rotl 13` işlemlerini kullanıyor. Bu sabit ve işlem örüntüsü MurmurHash3 32-bit finalizer/avalanche karıştırmasıyla uyumludur; önceki parçalardaki hash adayı `$f20461` ile aynı aileye işaret eder. Fonksiyon ayrıca tablo kaydı ve durum/alan kontrolleri yapıyor. En güvenli sınıflandırma hash tabanlı değer/kimlik hesaplama veya karşılaştırma adayıdır; bunun paket checksum'i, şifreleme veya ağ doğrulaması olduğu gösterilmedi.
- `$f29908` (satır 28.079; yaklaşık 83.087 karakter) ve `$f29914` (satır 31.253; yaklaşık 98.671 karakter) sırasıyla 16 ve 14 adet `i32.xor` içeriyor. XOR bağlamlarının önemli kısmı `x ^ (x >> 31)` ardından çıkarma/karşılaştırma biçiminde işaretli tamsayıları işleme örüntüsüdür; rotasyon veya anahtar akışı örüntüsü görülmedi. Bunlar kriptografi adayı olarak sınıflandırılmadı.
- `$f31140` (satır 357.357; yaklaşık 1.274.771 karakter) çok büyük bir gövde ve 3.247 doğrudan çağrı içeriyor. Çağrılar ağırlıklı olarak ortak runtime/nesne yardımcılarına (`$f358`, `$f360`, `$Jf`, `$f364`, `$f400`, `$f435` vb.) gidiyor; gövdede XOR/rotasyon veya `memory.copy` yoğunluğu yok. Çok sayıda durum/nesne ve yardımcı çağrı içermesi nedeniyle yalnızca boyutundan ağ/paket işlevi sonucu çıkarılmadı.
- **Sonuç:** Parça 015'te önceki hash incelemeleriyle aynı MurmurHash3 32-bit finalizer sabitlerini kullanan yeni aday `$f30655` tespit edildi. `$f7421`'in `$f30703` içinden çağrıldığı doğrulandı; fakat bu çağrı bağlamı ağ gönderim zincirini kanıtlamıyor. Bu parçada oyun paketinin şifrelenmesi, çözülmesi veya WebSocket'e gönderilmesi kanıtlanmadı.

### Parça 015 devam notu

Öncelikli hedefli inceleme sırası:
1. `$f30655`: 44 byte kayıt yapısındaki byte alanlarının hangi veriyi temsil ettiğini, hash çıktısının nerede kullanıldığını ve çağıranlarını izle. MurmurHash3 benzerliğini paket checksum'i olarak etiketleme.
2. `$f30703` → `$f7421`: parametrelerin kaynağını ve sonuç tamponunun sonraki kullanımını incele; yalnızca bu veri akışı gerçek WebSocket köprüsüne bağlanırsa gönderim adayı say.
3. Önceki parçalardaki `$f20461`, `$f25038` ve `$f26232` hash/digest adaylarıyla karşılaştır; farklı hash rutinlerinin aynı alt sistemde kullanıldığı varsayılmamalı.
4. WASM import/export ve fonksiyon tablosu ilişkileri üzerinden tarayıcı tarafındaki WebSocket köprüsüne veri akışını aramaya devam et.

- **Kanıt:** Tam dosya alındı; boyut, satır/fonksiyon tanımı, doğrudan/dolaylı çağrı ve temel opcode sayımları hesaplandı; `$f30655`, `$f29908`, `$f29914`, `$f30703` ve `$f31140` hedefli incelendi.
- **Yorum:** `$f30655` MurmurHash3 32-bit finalizer ile güçlü biçimde uyumlu hash/karıştırma adayıdır.
- **Henüz bilinmiyor:** `$f30655` hash çıktısının üst seviye amacı; `$f7421` çağrısının gerçek veri türü ve sonraki kullanım zinciri; oyun paketini oluşturan, şifreleyen ve WebSocket'e veren gerçek fonksiyon zinciri.


## Parça 016 — `index_wat_part_016.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_016.wat
- İnceleme tarihi: 2026-12-07
- GitHub `main` dalından tam dosya içeriği alındı; blob SHA: `d69535f42b6ad68b8779cafcb3cdbf98f70b6fb5`.
- Dosya boyutu: 20.971.509 karakter; satır sayısı: 867.672.
- 7.026 WASM fonksiyon tanımı bulundu. İlk tanım `$f33689` (satır 24.774), son tanım `$f40714` (satır 867.578). Tanım kimlikleri bu aralıkta kesintisiz.
- İlk 24.773 satır, önceki parçadan devam eden bir fonksiyon gövdesidir; bu nedenle dosyanın başı yeni bir fonksiyon tanımıyla başlamaz.
- Doğrudan `call $...` biçiminde 47.056 çağrı satırı ve 2.073 farklı doğrudan çağrı hedefi sayıldı; ayrıca 2.612 `call_indirect` kullanımı bulundu.
- En sık doğrudan çağrılan hedefler: `$Jf` (5.084), `$f384` (2.484), `$f357` (2.395), `$f359` (2.363), `$f360` (2.216), `$f386` (2.077), `$f361` (1.449), `$f364` (1.426), `$f400` (1.264), `$f397` (1.156). Çağrı sıklıkları tek başına hedeflerin işlevini veya ağ/kripto rolünü kanıtlamaz.
- Dosya genelinde 428 `i32.xor`, 78 `i64.xor`, 12 `i64.rotl`, 0 `i32.rotl`, 201 `memory.copy`, 57 `memory.fill`, 2.612 `call_indirect`, 7.379 `v128`, 953 `i32.mul` ve 321 `i64.mul` komutu sayıldı. XOR, rotasyon, çarpma ve SIMD komutları tek başına şifreleme kanıtı değildir.
- Açık metin taramasında `WebSocket`, `socket`, `encrypt`, `decrypt`, `crypto`, `packet`, `payload`, `send`, `receive`, `crc`, `GodotWebSocket` veya `_godot_js_websocket_send` eşleşmesi bulunmadı. Anonimleştirilmiş WASM sembollerinde bu negatif arama, ağ/kripto işlevlerinin bulunmadığını kanıtlamaz.

### Önemli aday: `$f40048` — XXH64 ailesiyle güçlü yapısal eşleşme

- Fonksiyon satır 793.217'de başlıyor; gövdesi yaklaşık 3.733 karakter. İki parametre alıyor (`p0: i32`, `p1: i32`) ve `i64` sonuç döndürüyor. İlk parametre bellek adresi, ikinci parametre uzunluk olarak kullanılıyor.
- Uzunluk en az 32 byte olduğunda 32 byte'lık bloklar halinde dört adet 64-bit sözcük okunuyor. Her sözcük üzerinde `0xC2B2AE3D27D4EB4F` (işaretli gösterimle -4417276706812531889) ile çarpma, toplama, 31 bit sola döndürme ve `0x9E3779B185EBCA87` (işaretli gösterimle -7046029288634856825) ile çarpma uygulanıyor.
- Dört akümülatör daha sonra 7, 1, 12 ve 18 bit döndürmelerle birleştiriliyor. Bu 32-byte stripe / dört 64-bit lane / rotasyon ve çarpma örüntüsü XXH64 (xxHash 64-bit) ailesinin temel yapısıyla güçlü biçimde örtüşüyor. Kısa girdiler için `0x27D4EB2F165667C5` (2870177450012600261) sabiti kullanılıyor.
- Bununla birlikte, gövdedeki bazı merge/karıştırma sabitleri standart XXH64 referans sabitleriyle birebir aynı görünmüyor. Bu nedenle en temkinli sınıflandırma **XXH64 ailesinden türemiş veya benzer, 64-bit non-cryptographic hash adayı**dır; standart XXH64'ün birebir uygulaması olduğu kesinleştirilmedi.
- Fonksiyon sonunda `$f12405` çağrısı var. Bu hedefin ilgili önceki parçalardaki tanımı ve çağrı bağlamı ayrıca incelenmeden kısa girdi/tail işleme rolü kesinleştirilmemeli.
- Bu dosyada `$f40048`'i doğrudan çağıran bir fonksiyon bulunmadı. Dolaylı çağrı tablosu üzerinden kullanılıp kullanılmadığı ve hash sonucunun hangi üst seviye alt sistemde tüketildiği bilinmiyor.
- Bu bulgu bir hash/karıştırma rutini yönündedir; şifreleme, paket bütünlüğü kontrolü veya ağ kimlik doğrulaması olarak yorumlanamaz.

### Diğer XOR kullanan adaylar

- `$f38307`, `$f38314`, `$f38330` ve `$f38333` gövdelerinde 12–36 arası XOR kullanımı bulundu. Bu rutinlerde `-1640531535` (0x9E3779B1) ve 64-bit sabitlerle çarpma, bellek tamponları/alanları, kaydırmalar ve çok sayıda yardımcı çağrı görülüyor.
- `$f38330` ve `$f38333` özellikle büyük tampon/nesne durumları, indeks ve sınır hesapları içeriyor. Mevcut gövde kesitleri bu fonksiyonların paket şifreleme veya ağ gönderim rutini olduğunu göstermiyor; görevleri bu incelemede sınıflandırılmadı.
- `$f40048` dışında bu parçada yüksek sayıda rotasyon içeren başka bir fonksiyon gövdesi bulunmadı; toplam 12 adet `i64.rotl` işleminin tamamı `$f40048` içinde.
- Bu parçada hash adayı `$f40048` için önceki bölümlerdeki `$f20461`, `$f25038`, `$f26232` ve `$f30655` ile aynı algoritma olduğu sonucu çıkarılmadı. Bunlar ayrı adaylar olarak tutulmalı.

### Parça 016 sonucu ve devam

- **Sonuç:** Parça 016'da en belirgin yeni bulgu, `$f40048` fonksiyonunun XXH64 ailesiyle güçlü yapısal benzerlik gösteren 64-bit hash rutini olmasıdır. Bazı sabitlerin standart XXH64 ile birebir örtüşmemesi nedeniyle birebir algoritma eşleşmesi kesinleştirilmedi. Bu bulgu şifreleme kanıtı değildir.
- **Kanıt:** Tam dosya alındı; boyut, satır/fonksiyon sayıları, doğrudan/dolaylı çağrı ve opcode sayımları çıkarıldı; `$f40048` gövdesi ve seçili XOR kullanan fonksiyonlar hedefli incelendi.
- **Yorum:** `$f40048` büyük olasılıkla 64-bit non-cryptographic hash/karıştırma işlevi; diğer XOR kullanan adayların rolleri belirsiz.
- **Henüz bilinmiyor:** `$f40048`'in dolaylı çağrı tablosu ve üst seviye çağıranları; `$f12405` yardımcı çağrısının tam rolü; hash çıktısının hangi veriye uygulandığı ve nerede kullanıldığı; oyun paketini oluşturan, şifreleyen/çözen ve WebSocket'e veren gerçek fonksiyon zinciri.
- **Sonraki adım:** `$f40048` için önceki parçalardaki tanımları/çağıranları ve fonksiyon tablosu kullanımını incele; hash girdisinin ve sonucunun veri akışını izle. Bunu paralel olarak WASM import/export ve tarayıcı WebSocket köprüsüne giden gerçek tampon akışıyla ilişkilendir. Hash işlevini paket şifreleme olarak etiketleme.



## Parça 017 — `index_wat_part_017.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_017.wat
- İnceleme tarihi: 2026-12-07
- GitHub `main` dalından tam dosya içeriği alındı; blob SHA: `37aa87d35d4f084dda2f0d27df5a4b05f9ff55d7`.
- Dosya boyutu: 20.971.520 karakter; satır sayısı: 768.307.
- 4.259 WASM fonksiyon tanımı bulundu. İlk tanım `$f40715` (satır 151), son tanım `$f44973` (satır 768.186). Tanım aralığı bu parçada `$f40715`–`$f44973`.
- İlk fonksiyon tanımından önce 150 satırlık bir devam bölümü bulunuyor; parça bir önceki fonksiyon gövdesinin devamıyla başlıyor.
- Doğrudan `call $...` biçiminde 39.945 çağrı satırı ve 4.240 `call_indirect` kullanımı sayıldı.
- En sık doğrudan çağrılan hedefler: `$Jf` (6.291), `$f368` (3.183), `$f360` (3.054), `$f359` (2.148), `$f357` (1.723), `$f361` (990), `$f379` (970), `$f378` (970), `$f380` (970), `$f375` (872), `$f369` (739), `$f366` (716). Bu sıklıklar ortak runtime/nesne yardımcılarının yoğun kullanımını gösterir; tek başına ağ işlevi kanıtı değildir.
- Dosya genelinde 178 adet `i32.xor/i64.xor`, 20 adet `i32.rotl/i64.rotl`, 171 `memory.copy` ve 181 `memory.fill` komutu sayıldı. XOR/rotasyon sayıları önceki bazı parçalara göre düşüktür; tek başına kriptografi göstergesi değildir.
- Açık metin taramasında `WebSocket`, `socket`, `encrypt`, `decrypt`, `crypto`, `packet`, `payload`, `GodotWebSocket` veya `_godot_js_websocket_send` eşleşmesi bulunmadı. Anonim semboller nedeniyle bu negatif arama ağ/şifreleme işlevlerinin bulunmadığını kanıtlamaz.

### Hedefli adaylar: `$f43471` ve `$f43483` — MurmurHash3 benzeri karıştırma adımı

- `$f43471` (satır yaklaşık 475 binler bölgesinde) ve `$f43483` gövdelerinde tekrarlanan 32-bit aritmetik örüntü görüldü: `461845907` (0x1B873593) ile çarpma, XOR, `rotl 13`, ardından 5 ile çarpma ve `430675100` sabitiyle toplama/çıkarma biçiminde güncelleme.
- Bu sabit/işlem dizisi MurmurHash3 x86 32-bit blok karıştırma adımının `h1` güncellemesiyle güçlü biçimde uyumludur. Gövdelerde ayrıca `-862048943` (0xCC9E2D51) ile ilişkili çarpma ve 15-bit rotasyon bağlamları bulunur; bu da MurmurHash3 ailesi eşleşmesini destekler.
- `$f43471` yaklaşık 31.145 karakterlik ve `$f43483` yaklaşık 58.988 karakterlik gövdelerdir. Her ikisinde de hash karıştırma dizisi birden fazla yerde tekrar eder; fonksiyonların geri kalanı yoğun nesne/alan erişimleri ve yardımcı çağrılar içerir.
- En güvenli yorum, bu iki fonksiyonun MurmurHash3 benzeri 32-bit hash/karıştırma işlemini daha büyük bir veri/nesne işleme bağlamında kullandığıdır. Bu bulgu paket checksum'i, şifreleme veya ağ kimlik doğrulaması olduğunu göstermez. Hash girdisinin semantik türü ve sonucun tüketildiği üst seviye işlem belirlenmedi.
- Bu incelemede `$f43471` veya `$f43483` için doğrudan çağıran bağlantısı kesinleştirilmedi; fonksiyon tablosu/indirect-call ilişkileri ayrıca izlenmeli.

### Parça 017 sonucu ve devam

- **Sonuç:** Parça 017'de en anlamlı kriptografik görünümlü örüntü, `$f43471` ve `$f43483` içindeki MurmurHash3 x86 32-bit karıştırma dizisidir. Bu, önceki parçalarda görülen MurmurHash3 benzeri adaylarla aynı algoritma ailesini destekler; ancak hash'in ağ paketleriyle ilişkisi gösterilmedi.
- **Paket gönderimi/şifreleme:** Bu parçada oyun paketinin şifrelenmesi, çözülmesi veya WebSocket'e verilmesi yönünde doğrudan kanıt bulunmadı.
- **Kanıt:** Tam dosya alındı; boyut, satır/fonksiyon sayıları, doğrudan/dolaylı çağrı ve opcode sayımları çıkarıldı; `$f43471` ve `$f43483` gövdelerindeki XOR/rotasyon çevreleri incelendi.
- **Yorum:** İki fonksiyon MurmurHash3 benzeri hash karıştırma adımını içeriyor. Bu, şifreleme değil hash işlemidir.
- **Henüz bilinmiyor:** Hash girdilerinin neyi temsil ettiği; hash çıktılarının nerede kullanıldığı; iki fonksiyonun gerçek çağıranları ve dolaylı tablo hedefleri; oyun paketini oluşturan, şifreleyen/çözen ve WebSocket'e veren gerçek fonksiyon zinciri.
- **Sonraki adım:** `$f43471` ve `$f43483` için çağrı tablosu/indirect-call hedeflerini ve tüm parçalardaki çağıranlarını bul; girdilerinin kaynak alanlarını ve hash sonuçlarının tüketildiği noktaları izle. Önceki MurmurHash3 adaylarıyla aynı alt sistemde olduklarını varsayma. Paralelde WASM import/export ile tarayıcı WebSocket köprüsüne giden tampon veri akışını araştırmaya devam et.


## Parça 018 — `index_wat_part_018.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_018.wat
- İnceleme tarihi: 2026-12-07
- GitHub `main` dalından tam dosya içeriği alındı; blob SHA: `c7b83339d21bcdab8228c45530ca6a04f29e5133`.
- Dosya boyutu: 20.971.498 karakter; satır sayısı: 796.823.
- 6.255 WASM fonksiyon tanımı bulundu. İlk tanım `$f44974` (satır 61), son tanım `$f51228` (satır 793.395). İlk fonksiyon tanımından önce 60 satırlık bir devam bölümü bulunuyor.
- Doğrudan `call $...` biçiminde 40.108 çağrı ve 4.326 `call_indirect` kullanımı sayıldı.
- En sık doğrudan çağrılan hedefler: `$Jf` (5.408), `$f365` (2.461), `$f359` (1.905), `$f357` (1.808), `$f372` (1.724), `$f360` (1.685), `$f366` (1.358), `$f369` (1.198), `$f364` (1.069), `$f358` (1.023), `$f362` (664), `$f368` (587). Bu sıklıklar ortak runtime/nesne yardımcılarının yoğun kullanımını gösterir; tek başına ağ işlevi kanıtı değildir.
- Dosya genelinde 185 adet `i32.xor/i64.xor`, 10 adet `i32.rotl/i64.rotl`, 120 `memory.copy` ve 164 `memory.fill` komutu sayıldı. Rotasyon sayısının düşük olması, tek başına kriptografik bir alt sistem bulunduğu anlamına gelmez.
- Açık metin taramasında `WebSocket`, `socket`, `encrypt`, `decrypt`, `crypto`, `packet`, `payload`, `GodotWebSocket` veya `_godot_js_websocket_send` eşleşmesi bulunmadı. Anonim semboller nedeniyle bu negatif arama ağ/şifreleme işlevlerinin bulunmadığını kanıtlamaz.

### Yeni aday: `$f49144` — MurmurHash3 x86 32-bit fmix32

- `$f49144` fonksiyonu satır 462.358'de başlıyor; 8.158 satırlık bir gövdeye sahip. Gövdesinde aşağıdaki 32-bit avalanche/finalizer dizisi bulundu:
  - `h ^ (h >> 16)`
  - `* -2048144789` (unsigned hex: `0x85EBCA6B`)
  - `h ^ (h >> 13)`
  - `* -1028477387` (unsigned hex: `0xC2B2AE35`)
  - `h ^ (h >> 16)`
- Sabitler ve kaydırma sırası MurmurHash3 x86 32-bit `fmix` finalizer'ıyla birebir örtüşür. Bu nedenle bu kod parçası yalnızca genel bir benzerlik değil, **MurmurHash3 fmix32 adımının güçlü/birebir algoritmik eşleşmesidir**.
- Ancak fonksiyonun tamamı çok daha büyük bir nesne/iş mantığı gövdesidir. Bu dizinin hangi girdiye uygulandığı ve sonucun nerede tüketildiği henüz çıkarılmadı. Dolayısıyla `$f49144` fonksiyonunun tamamını “hash fonksiyonu” diye sınıflandırmak veya bu hash'in ağ paketlerine ait olduğunu söylemek doğru değildir.
- Bu parçada `$f49144` adına doğrudan `call $f49144` çağrısı bulunmadı. Dolaylı çağrı tablosu kullanımı ve başka WAT parçalarındaki çağıranlar henüz araştırılmadı.

### Ek 64-bit karıştırma adayları: `$f45809` ve `$f45810`

- `$f45809` (satır 112.264; 2.380 satır) ve `$f45810` (satır 114.644; 1.939 satır) gövdelerinde 64-bit XOR, kaydırma ve çarpma işlemlerinden oluşan tekrarlanan bir karıştırma dizisi görüldü.
- Görünen dizide `x ^ (x << 18)` benzeri başlangıç işlemini, sağa kaydırma ile XOR ve `21` / `65` sabitleriyle çarpma adımları izliyor; son aşamalarda 31, 11 ve 22 bitlik sağa kaydırmalar kullanılıyor. `$f45810` içinde ayrıca MurmurHash3 fmix32 ile aynı `0x85EBCA6B` ve `0xC2B2AE35` sabitlerini kullanan 32-bit bir karıştırma alt dizisi de var.
- Bu yapı hash/avalanche veya kimlik/anahtar türetme amaçlı karıştırma olasılığını düşündürür; fakat yalnızca bu kesitlerden standart bir algoritma adı, kriptografik güvenlik veya ağ protokolü görevi atanamaz. Fonksiyon imzaları ve çevrelerindeki nesne/alan erişimleri veri akışının ayrıca izlenmesini gerektiriyor.
- Bu iki fonksiyon için de bu dosya içinde doğrudan çağrı bulunmadı. Bu durum dolaylı çağrı veya başka parçalardan çağrı olasılığını dışlamaz.

### Diğer dikkat çeken fonksiyonlar

- `$f49749` (satır 534.040; 3.879 satır) çok sayıda XOR içeriyor; ancak işlemlerin önemli bölümü bayrak/koşul birleştirme ve kontrol akışı mantığında görünüyor. Mevcut kanıtla kriptografik veya hash fonksiyonu olarak sınıflandırılmadı.
- `$f49135` (satır 447.831; 3.330 satır) içindeki XOR kullanımları çoğunlukla durum alanındaki bit bayraklarını değiştirme biçiminde. Bu da XOR sayısının tek başına şifreleme kanıtı olmadığını gösteren bir örnek.
- `$f48700` içindeki XOR örüntüleri 64-bit alanların maske/kontrol karşılaştırmalarında kullanılıyor; paket şifreleme kanıtı elde edilmedi.

### Parça 018 sonucu ve devam

- **Sonuç:** Parça 018, MurmurHash3 x86 32-bit `fmix32` adımının WASM içinde bulunduğuna dair güçlü ve algoritmik olarak birebir bir kanıt sağlıyor (`$f49144`; ayrıca `$f45810` içinde aynı sabitlerle bir alt dizi). Önceki parçalardaki MurmurHash3 benzeri karıştırma adaylarıyla birlikte değerlendirilmeli; fakat fonksiyonlar arası veri akışı kanıtlanmadan aynı hash uygulamasının parçası oldukları varsayılmamalı.
- **Paket gönderimi/şifreleme:** Bu parçada oyun paketinin şifrelenmesi, çözülmesi veya WebSocket'e verilmesi yönünde doğrudan kanıt bulunmadı. Hash/finalizer kodu şifreleme değildir.
- **Kanıt:** Tam dosya alındı; boyut, satır/fonksiyon sayıları, doğrudan/dolaylı çağrı ve seçili opcode sayımları çıkarıldı; `$f49144`, `$f45809`, `$f45810`, `$f49749` ve `$f49135` gövdelerindeki karıştırma/XOR çevreleri hedefli incelendi.
- **Yorum:** `$f49144` içinde MurmurHash3 fmix32 finalizer'ı bulunuyor. 64-bit diziler ayrı hash/karıştırma adayları olarak tutulmalı; henüz standart algoritma veya ağ görevi olarak etiketlenmemeli.
- **Henüz bilinmiyor:** Hash girdilerinin semantik türü; girdinin ağ paketinden gelip gelmediği; hash çıktısının nerede kullanıldığı; aday fonksiyonların dolaylı çağrı tablosu hedefleri ve gerçek çağıranları; oyun paketini oluşturan, şifreleyen/çözen ve WebSocket'e veren gerçek fonksiyon zinciri.
- **Sonraki adım:** `$f49144` ve `$f45809/$f45810` için tüm WAT parçalarında çağıranları ve dolaylı tablo referanslarını ara; finalizer'a giren değerin kaynağını ve çıkan değerin tüketildiği noktayı izle. Özellikle hash girdisinin ağ tamponu, paket uzunluğu/opcode veya oyun nesnesi alanı olup olmadığını kanıtla. Hash işlevlerini paket şifreleme olarak etiketleme; WASM import/export ve WebSocket köprüsüne giden tampon akışını paralel izlemeye devam et.


## Parça 019 — `index_wat_part_019.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_019.wat
- İnceleme tarihi: 2026-12-07
- GitHub `main` dalındaki dosya alındı; blob SHA: `9f09f422e42460cdd1b16271085da7ef2dab0b7b`.
- Alınan içerik: 20,971,519 karakter, 796,438 satır.
- Bu parça önceki WAT bölümünün devamından başlıyor: ilk `$f` fonksiyon tanımı satır 875'te `$f51229`; son görülen tanım satır 796427 civarında `$f60421`. İlk 874 satır önceki fonksiyon gövdesinin devamı; son fonksiyon da parça sınırında kesiliyor. Bu nedenle sınırdaki fonksiyonlar tek başına tam gövde kabul edilmemeli.
- 9,191 adet `$fN` fonksiyon tanımı, 0 doğrudan `call $fN` çağrısı ve 0 `call_indirect` kullanımı sayıldı.
- Dosya genelinde 0 adet 32/64-bit XOR ve 0 adet 32/64-bit rotate-left komutu bulundu. Rotate-left komutları 30 ayrı fonksiyonda tekil görünüyor; bu fonksiyonların hiçbirinde aynı gövde içinde XOR komutu bulunmadı. XOR yoğunluğu ve rotasyonlar bu parçada tek bir açık hash/şifreleme karıştırma çekirdeği oluşturmuyor.
- Açık metin taramasında WebSocket/socket, encrypt/decrypt, crypto, packet/payload veya `_godot_js_websocket_send` gibi anlamlı adlandırılmış ağ/şifreleme sembolleri bulunmadı. Anonim/optimize WASM sembolleri nedeniyle bu negatif tarama tek başına dışlayıcı değildir.

### Önemli bulgu: `$f56560` tanımı bu parçada bulundu

- `$f56560` satır 540.597'de başlıyor; 6 adet `i32` parametresi var ve gövdesi 142 satır.
- Gövde içindeki doğrudan çağrılar: `$f360`, `$f576`, `$f8080` ve `$Jf`; ayrıca `$a.Af` adlı import/host-call biçimindeki sembole çağrı yapıyor. Çağrı argümanları arasında sabit `458` ve `459` değerleri bulunuyor.
- Akış, `$a.Af` çağrısının sonucunu kontrol ediyor; negatif sonuçta hata kodu `5` yazıp çıktı alanını sıfırlıyor, aksi durumda `$f8080` ile sonucu çıktı yapısına aktarıyor. Ayrıca referans sayacı azaltma ve gerekirse `$Jf` temizleme çağrıları var.
- Bu yapı, dış/host fonksiyon çağrısı ve sonuç tamamlama/çıktı işleme sarmalayıcısıyla uyumludur. Ancak `$a.Af` sembolünün hangi JavaScript/Godot metoduna karşılık geldiği bu parçada çözümlenmiyor. Dolayısıyla `$f56560`'ı doğrudan oyun paketi şifreleme veya WebSocket gönderme fonksiyonu olarak etiketlemek için kanıt yok.
- Bu dosya içinde `call $f56560` biçiminde doğrudan çağrı bulunmadı. Dolaylı çağrı tablosu hedefi veya diğer parçalardan gelen çağıran ilişkisi henüz kurulmadı. Önceki notlarda `$f56560` için izlenen gönderim/host-köprüsü hipotezi, bu gövdeyle birlikte yeniden değerlendirilmelidir; bu bulgu tek başına gönderim zincirini doğrulamaz.

### Hash/şifreleme değerlendirmesi

- XOR sayısı yüksek olsa da rotate-left komutlarının XOR ile aynı fonksiyon gövdesinde birleşmemesi ve `$f56560` gövdesinde XOR/rotasyon bulunmaması, bu parçadan yeni bir hash veya şifreleme algoritması çıkarmayı desteklemiyor.
- Bu parçada MurmurHash3, RIPEMD-160 veya önceki parçalardaki hash adaylarıyla algoritmik olarak birebir eşleşen yeni bir çekirdek saptanmadı.
- **Paket gönderimi/şifreleme:** Oyun paketinin bu parçada şifrelendiği/çözüldüğü veya WebSocket'e verildiği doğrudan gösterilemedi. Önceki rapordaki PacketWriter → `Net.send(writer)` → `connection.send_payload` → `MSG_DATA` → WebSocketTransport → `Platform.socket_send()` → JS `obj.send()` katman zinciri, bu WAT kesitiyle henüz yeni bir WASM fonksiyonuna bağlanmış değil.

### Parça 019 sonucu ve devam

- **Kanıt:** `$f56560` fonksiyon gövdesi ve çağrı listesi çıkarıldı; fonksiyonun `$a.Af` host-call sembolüne gittiği ve sonucu `$f8080` üzerinden işlediği görüldü. Parça genelinde fonksiyon/çağrı/XOR/rotasyon sayımları yapıldı.
- **Yorum:** `$f56560` host-call/sonuç işleme sarmalayıcısı adayıdır; doğrudan şifreleme veya socket-send fonksiyonu olduğu kanıtlanmamıştır. Bu nedenle önceki parçalardaki `$f56560` atfı artık gövde kanıtıyla güncellenmeli, fakat görev etiketi kesinleştirilmemelidir.
- **Henüz bilinmiyor:** `$a.Af` importunun gerçek JS/Godot hedefi; 458/459 sabitlerinin anlamı; `$f56560` fonksiyonunun dolaylı tablo hedefleri ve diğer parçalardaki çağıranları; bu çağrıya giren verinin oyun paketi olup olmadığı.
- **Sonraki adım:** `$a.Af` importunun tanımını/import tablosundaki eşlemesini bul; 458 ve 459 metod/seçici değerlerini çöz; `$f56560` için tüm WAT parçalarında doğrudan ve dolaylı çağıranları ara. Ardından bu yolun `Platform.socket_send()` / `obj.send()` hattına veri taşıyıp taşımadığını doğrula. Paket şifrelemesi bulunduğu sonucuna varmak için şifreleme öncesi/sonrası tampon veri akışı ve algoritmik kanıt beklenmeli.


## Parça 020 — `index_wat_part_020.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_020.wat
- İnceleme tarihi: 2026-12-07
- GitHub `main` dalından tam içerik alındı; blob SHA: `64ce754a610580bd8f0f88dcf33f3591b51fcc08`.
- Dosya boyutu: 20.971.499 karakter; satır sayısı: 685.535.
- 8.557 WASM fonksiyon tanımı bulundu. İlk tanım `$f60422`, son tanım `$f68978`; tanım kimlikleri bu aralıkta kesintisizdir. Dosya başında önceki fonksiyonun son 3 satırı, sonunda ise `$f68978` gövdesinin devamı/kesilmiş bölümü bulunuyor; son fonksiyonun tam gövdesi bu parçadan çıkarılamaz.
- Doğrudan `call $...` biçiminde 35.997 çağrı ve 2.960 farklı doğrudan çağrı hedefi; ayrıca 3.572 `call_indirect` kullanımı sayıldı.
- Dosya genelinde 322 adet `i32.xor/i64.xor`, 9 adet `i32.rotl/i64.rotl`, 186 `memory.copy` ve 1.611 `memory.fill` komutu bulundu. XOR işlemi 174 fonksiyon gövdesinde, rotate-left işlemi yalnızca 2 gövdede yer alıyor; ikisinin kesişimi `$f68535` ve `$f68978`. Komut sayıları tek başına kriptografi veya paket şifreleme kanıtı değildir.
- Açık metin taramasında `WebSocket`, `socket`, `encrypt`, `decrypt`, `crypto`, `packet`, `payload`, `GodotWebSocket`, `_godot_js_websocket_send` veya `Platform.socket_send` eşleşmesi bulunmadı. Sembollerin anonim/optimize olması nedeniyle bu negatif tarama ilgili işlevlerin bulunmadığını kanıtlamaz.
- `$f56560` bu parçada tanımlı değil ve doğrudan `call $f56560` referansı da yok. Bu nedenle Parça 019'da bulunan host-call sarmalayıcısına bu bölümden yeni bir çağıran bağlantısı kurulamadı.

### Yeni algoritmik bulgu: `$f68535` — MurmurHash3 x86 32-bit karıştırma/finalizer örüntüsü

- `$f68535` satır aralığı itibarıyla yaklaşık 919 satırlık bir gövdeye ve bir `i32` ile beş `i64` parametreye sahip.
- Gövdede MurmurHash3 x86 32-bit ile uyumlu blok karıştırma dizisi tekrarlanıyor: `0x1B873593` (461.845.907 unsigned; WAT sabiti 461845907), XOR, 13-bit sola döndürme, 5 ile çarpma ve `0xE6546B64` karşılığı olan `-430675100` ekleme işlemi (WAT'ta `430675100` çıkarma biçiminde).
- Aynı gövdede MurmurHash3 x86 32-bit `fmix32` finalizer'ının ayırt edici sabitleri de bulunuyor: `-2048144789` (0x85EBCA6B) ve `-1028477387` (0xC2B2AE35); bunlar 16, 13 ve 16 bit sağa kaydırma/XOR adımlarıyla kullanılıyor.
- Bu sabit ve işlem sırası, fonksiyon içinde MurmurHash3 x86 32-bit hash karıştırma/finalizer kodu bulunduğuna dair güçlü algoritmik kanıttır. Ancak fonksiyonun bütününün yalnızca hash işi yaptığı, hash girdilerinin ağ paketi olduğu veya sonucun paket doğrulama/şifreleme için kullanıldığı gösterilmiş değildir.
- Bu parça içinde `call $f68535` doğrudan çağrısı bulunmadı. Dolaylı çağrı tablosu ve diğer parçalardaki çağıranlar henüz araştırılmadı. Beş `i64` parametrenin semantik anlamı da henüz çözülmedi.

### Diğer XOR/rotasyon örüntüsü: `$f68978`

- `$f68978` parça sonunda başlıyor ve yaklaşık 2,44 milyon karakterlik görünen gövdesi dosya sınırında kesiliyor. İçinde çok sayıda XOR kontrol/bit işlemi ve bir adet `i64.rotl 32` kullanımı görüldü.
- Gövdenin büyüklüğü ve kesilmiş olması nedeniyle bu fonksiyonun tamamı incelenmiş sayılmaz. Görülen tek 64-bit rotasyon ve XOR'lar, mevcut kesitte bir şifreleme algoritması tanımlamak için yeterli değildir. Şimdilik genel durum/bit alanı işleme adayı olarak açık bırakılmalı; kesin rol atanmamalıdır.

### Parça 020 sonucu ve devam

- **Kanıt:** Tam dosya alındı; boyut, satır/fonksiyon sayıları, çağrı ve opcode sayımları çıkarıldı. `$f68535` gövdesinde MurmurHash3 x86 32-bit blok karıştırma ve `fmix32` sabit/işlem dizileri görüldü. `$f56560` tanımı veya doğrudan çağrısı bu parçada yok.
- **Yorum:** `$f68535`, MurmurHash3 x86 32-bit hash işlemini içeren güçlü bir adaydır. Önceki parçalarda raporlanan MurmurHash3 benzeri fonksiyonlarla aynı algoritma ailesini kullanması, aynı üst seviye veri akışında olduklarını tek başına kanıtlamaz. Hash işlemi şifreleme değildir.
- **Paket gönderimi/şifreleme:** Bu parçada oyun paketinin şifrelendiği/çözüldüğü veya WebSocket'e verildiği yönünde doğrudan kanıt bulunmadı. Paket gönderimi ve şifreleme zinciri hâlâ fonksiyonlar arası veri akışıyla kanıtlanmayı bekliyor.
- **Henüz bilinmiyor:** `$f68535` fonksiyonunun gerçek çağıranları ve dolaylı tablo hedefleri; hash'e giren beş `i64` değerin kaynağı; hash çıktısının tüketildiği yer; önceki MurmurHash3 adaylarıyla aynı uygulama bağlamında olup olmadığı; `$f68978` fonksiyonunun tam görevi.
- **Sonraki adım:** `$f68535` için tüm WAT parçalarında doğrudan/dolaylı çağıranları ve fonksiyon tablosu hedeflerini bul; beş `i64` girdinin kaynak alanlarını ve hash çıktısının tüketildiği noktayı izle. Ağ tamponu, paket uzunluğu/opcode veya oyun nesnesi alanı ile bağlantısı kanıtlanmadan hash'i paket checksum'i ya da güvenlik mekanizması olarak etiketleme. `$f68978` için sonraki WAT parçası mevcut olduğunda gövde devamını tamamla. Paralelde WASM import/export ile tarayıcı WebSocket köprüsüne giden tampon akışını araştırmaya devam et.


## Parça 021 — `index_wat_part_021.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_021.wat
- İnceleme tarihi: 2026-12-07
- GitHub `main` dalından tam içerik alındı; blob SHA: `c1ebf4802a0d2e724e2f0ac5bba0e3adc7beaf86`.
- Dosya boyutu: 20.360.075 karakter; satır sayısı: 735.613.
- İlk 16.985 satır önceki fonksiyon gövdesinin devamı. İlk yeni fonksiyon tanımı satır 16.986'da `$f68979`; son sayısal fonksiyon `$f73837` (satır 728.924). Ardından `$If` adlı 6.582 satırlık büyük fonksiyon gövdesi geliyor. Toplam 4.860 fonksiyon tanımı: 4.859 adet `$fN` fonksiyonu ve `$If`.
- Doğrudan `call $...` biçiminde 32.015 çağrı ve 2.352 farklı çağrı hedefi; ayrıca 3.074 `call_indirect` kullanımı sayıldı.
- En sık doğrudan çağrılan hedefler: `$Jf` (4.820), `$f358` (2.317), `$f360` (2.020), `$f359` (1.355), `$f357` (1.291), `$f364` (1.157), `$f375` (1.015), `$f373` (812), `$f366` (710), `$f361` (644). Sıklıklar tek başına fonksiyonların ağ veya paket görevi olduğunu kanıtlamaz.
- Opcode sayımları: 418 `i32.xor`, 92 `i64.xor`, 18 `v128.xor`; 16 `i32.rotl` ve 21 `i32.rotr`; 231 `memory.copy` ve 290 `memory.fill`. XOR/rotasyon işlemlerinin bulunması tek başına şifreleme kanıtı değildir.
- Açık metin taramasında `WebSocket`, `socket`, `send`, `receive`, `encrypt`, `decrypt`, `AES`, `ChaCha`, `CRC`, `opcode`, `packet` veya `payload` adlandırmaları bulunmadı. Bu negatif tarama, optimize edilmiş/anonim fonksiyonlarda ağ veya kripto kodu bulunmadığını kanıtlamaz.
- `$f56560` bu parçada tanımlı değil; `call $f56560` doğrudan referansı da yok. Dolayısıyla Parça 019'da bulunan `$a.Af` host-call sarmalayıcısına bu parçadan yeni bir doğrudan çağıran bağlantısı kurulmadı.

### Yeni algoritmik bulgu: `$f69301` — PCG32 sözde-rastgele sayı üretimi

- `$f69301` satır 108.972'de başlıyor; 27 satırlık, parametresiz ve `i32` döndüren bir fonksiyon.
- Durum değerini bellek adresi `4810000` üzerinden okuyor; `6364136223846793005` sabitiyle çarpıp `4810008` adresindeki artış değerinin tek sayıya yuvarlanmış biçimini ekleyerek yeni durumu yazıyor.
- Çıktı aşamasında eski durum üzerinde `(state >> 45) XOR (state >> 27)` işlemi yapılıyor; sonuç 32 bite indirgeniyor ve eski durumun `state >> 59` üst bitlerinden türetilen miktarla `i32.rotr` uygulanıyor.
- Bu işlem dizisi PCG32'nin standart XSH-RR çıktı dönüşümü ve LCG durum güncellemesiyle algoritmik olarak eşleşir. Bu nedenle fonksiyon **PCG32 PRNG adayı değil, PCG32 üretim adımıyla güçlü/birebir eşleşme** olarak kaydedilebilir.
- Bu, sözde-rastgele sayı üretimidir; kriptografik güvenli rastgelelik veya oyun ağı/paket şifrelemesi olduğu anlamına gelmez. Fonksiyonun çağıranları ve üretilen sayının oyun mantığında nerede kullanıldığı henüz belirlenmedi.

### Diğer karıştırma / veri dönüşümü adayları

- `$f72738` (satır 502.576–506.414; yaklaşık 170.690 karakter) büyük bir nesne/iş mantığı gövdesidir. İçinde bir 64-bit değer üzerinde `x XOR (x << 18)` benzeri başlangıç, ardından sağa kaydırma/XOR ve `21` / `65` sabitleriyle çarpma, son olarak 31, 11 ve 22 bitlik kaydırma/XOR adımlarından oluşan bir karıştırma dizisi bulundu (satır 506.127–506.155). Bu örüntü önceki parçalarda kaydedilen 64-bit karıştırma adaylarıyla benzerlik gösterir. Ancak fonksiyonun tamamı hash fonksiyonu olarak sınıflandırılamaz; girdinin semantik türü ve sonucun kullanıldığı yer bilinmiyor. Paket checksum'i veya şifreleme olarak etiketlemek için kanıt yok.
- `$f73179` (satır 557.321–557.555; 235 satır), `$f26185` çağrısından sonra 16-byte adımlı kayıtlar üzerinde 4×4 adet 32-bit sözcük işliyor. Gövdede `0x00FF00FF` maskesi, 8/16/24 bit döndürmeler, byte-lane ayırma/birleştirme ve XOR işlemleri bulunuyor. Bu, blok/kelime düzeyinde bir bit-byte dönüşümüdür; mevcut kanıt belirli bir standart şifreleme veya hash algoritmasını doğrulamıyor. Ağ paketiyle bağlantısı da gösterilmedi.
- `$f73191` (satır 558.050–558.206) benzer `0x00FF00FF` maskeleri ve 8/24-bit döndürmeler içeriyor; yalnızca bir XOR görülüyor ve `$f3538` çağrısı yapıyor. Tek başına kripto/hash işlevi olarak sınıflandırılmadı.
- `$f69301` dışındaki XOR+rotasyon kesişimlerinde `$f72973` (145 satır) ve `$f73191` gibi küçük yardımcılar da var; mevcut gövdeler standart şifreleme algoritması veya ağ paket akışı kanıtı sunmuyor.
- `$If` fonksiyonu 6.582 satır ve yaklaşık 794.397 karakter. Çok sayıda `$a.*` host-call sembolü ve `$f*` çağrısı içeriyor; ayrıca dosyanın sonunda 24 export ve `$f67452` start fonksiyonu bildiriliyor. Bu parçada import tanımı yer almıyor. `$If` fonksiyonunun üst seviye rolü ve host-call'ların hangi JS/Godot işlevlerine karşılık geldiği ayrıca eşlenmeli.

### Parça 021 sonucu ve devam

- **Kanıt:** Tam dosya alındı; satır/fonksiyon/çağrı/opcode sayımları yapıldı. `$f69301` içindeki LCG sabiti, state update ve XSH-RR çıktı dönüşümü PCG32 ile eşleşiyor. `$f72738` içinde 64-bit karıştırma alt dizisi; `$f73179` içinde 4×4 kelime üzerinde bit-byte dönüşümü gözlendi.
- **Yorum:** `$f69301` PCG32 sözde-rastgele sayı üretimidir. `$f72738` 64-bit hash/avalanche benzeri karıştırma adayı; `$f73179` ise blok/kelime veri dönüşümü adayı olarak tutulmalı. Son iki adayın kesin algoritması ve semantik görevi henüz kanıtlanmadı.
- **Paket gönderimi/şifreleme:** Bu parçada oyun paketinin şifrelendiği/çözüldüğü veya WebSocket'e verildiği doğrudan gösterilmedi. PCG32 varlığı kriptografik rastgelelik kanıtı değildir.
- **Henüz bilinmiyor:** `$f69301` çağıranları ve PRNG çıktısının kullanım yeri; `$f72738` karıştırma girdisinin kaynağı ve çıktısının tüketicisi; `$f73179` dönüşümünün algoritması ve veri türü; `$If` host-call sembollerinin JS/Godot eşlemesi; `$f56560` için dolaylı tablo/çağıran ilişkileri.
- **Sonraki adım:** `$f69301`, `$f72738` ve `$f73179` için tüm WAT parçalarında doğrudan/dolaylı çağıranları bul ve girdiden çıktıya veri akışını izle. Özellikle `$f72738`'deki 64-bit karıştırma girdisinin ağ tamponu/opcode/paket uzunluğu mu yoksa oyun nesnesi/veri durumu mu olduğunu kanıtla. `$If` içindeki host-call'ları import tablosu ve JS tarafındaki WASM import eşlemesiyle ilişkilendir. Paket gönderimi veya şifreleme sonucuna varmak için WebSocket'e ulaşan tampon veri akışı gösterilmeli.

## Parça 022 — `index_wat_part_022.wat`

- Kaynak: https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_022.wat
- İnceleme tarihi: 2026-12-07
- GitHub `main` dalından tam içerik alındı; blob SHA: `54dec05fb95f7f1cc58e7a7fc9535064cbd034b9`.
- Dosya boyutu: 8,681,907 karakter (yaklaşık 8.68 MB); 1376 dolu satır (sonda boş satır mevcut).
- Bu parça önceki bölümlerdeki gibi fonksiyon gövdeleri içermiyor: dosyada satır başında 1,376 adet `(data $dN ...)` veri segmenti bildirimi var; kimlikler `$d3`–`$d1378`. Satır başında `(func)`, `(import)` veya `(export)` bildirimi bulunmadı. Dolayısıyla bu bölümden yeni WASM fonksiyon tanımı, doğrudan çağrı grafiği veya opcode/kriptografi komut sayımı çıkarılamaz.
- Veri segmentleri; UTF-8/ASCII metinleri, ikili tablolar, sayısal sabitler, kaynak/şema metinleri ve motor sınıf/metot adları gibi statik belleğe yerleştirilen içerikler taşıyor. Görünen metin örnekleri arasında `Memory limit exceeded`, `Allocation limit exceeded`, `Out of memory`, `File not found`, `Cyclic node hierarchy`, `Feature disabled`, `ImageLoaderBMP`, `GDScriptParser` ve `MethodBind` bulunuyor. Bunlar Godot/uygulama runtime kaynakları ve hata/metadata metinleriyle uyumlu; tek başına oyun ağı veya paket protokolü anlamına gelmez.
- Metin taramasında `WebSocket`, `socket`, `send`, `receive`, `encrypt`, `decrypt`, `crypto`, `packet` ve `payload` gibi parçalı eşleşmeler de görüldü; ancak bunların bir bölümü veri segmentlerindeki serbest metin/binary içeriğin içinden gelen alt dizelerdir. Bu nedenle bunlar işlev/çağrı kanıtı olarak değerlendirilmedi. `_godot_js_websocket_send` ve `Platform.socket_send` adları bu dosyada bulunmadı.
- Bu parça, Parça 021'deki son fonksiyon/export/start tanımlarından sonra gelen statik data bölümünü temsil ediyor. Parça 021'de kaydedilen `$If` gövdesi, export'lar ve `$f67452` start fonksiyonu bulgularına yeni bir fonksiyon veya çağrı bağlantısı eklemiyor.

### Parça 022 sonucu ve devam

- **Kanıt:** Tam dosya alındı; 1,376 data segmenti sayıldı; `$d3`–`$d1378` aralığı doğrulandı. Fonksiyon/import/export bildirimi bulunmadı.
- **Yorum:** Bu parça WAT modülünün statik veri segmentleri bölümüdür; içerik ağırlıklı olarak motor/runtime metinleri ve ikili statik tablolardan oluşur. Görülen ağ/kriptografi kelime parçaları tek başına işlevsel kanıt değildir.
- **Paket gönderimi/şifreleme:** Bu parçada paket hazırlama, şifreleme/çözme veya WebSocket gönderimi yapan bir fonksiyon bulunmuyor; bölüm statik data içeriyor.
- **Sonraki adım:** Parça 022 için fonksiyon analizi gerekmiyor. Önceki parçalardaki adayların (özellikle `$f56560`/`$a.Af`, `$If` host-call'ları, `$f68535`, `$f69301`, `$f72738` ve `$f73179`) çağıranları, import eşlemeleri ve veri akışları üzerinden birleştirilmesine devam edilmeli.


## İkinci aşama — Çalışma zamanı WebSocket gönderim izinin WAT fonksiyonlarıyla eşleştirilmesi

- İnceleme tarihi: 2026-12-07
- Ek incelenen mevcut depo dosyaları: `çıktı.txt`, `ko_functions.txt`, `ko_trace_functions.txt`.
- Bu aşamada 22 WAT parçası baştan taranmadı; daha önce çıkarılmış fonksiyon gövdeleri ve çalışma zamanı kayıtları çapraz eşleştirildi.

### Kesin çalışma zamanı kanıtı: `$f56560` WebSocket.send çağrı zincirinde

`çıktı.txt` içindeki `[KO SEND STACK]` kaydı şu çağrı sırasını veriyor:

```text
WebSocket.send
  send @ VM69459:58
    _godot_js_wrapper_object_call @ index.js:1
      $func56560 @ index.wasm:0x1cf3a59
        $func7421 @ index.wasm:0x41d934
          $func2316 @ index.wasm:0x16c6ef
            $func43550 @ index.wasm:0x19c4f54
              $func9026 @ index.wasm:0x4ed7b3
                ... aynı f7421 → f2316 → f43550 → f9026 dizisi birkaç kez ...
                  $func792
                    $func5102
                      $func661
                        $func24191
                          $func24194
                            $func65964
                              $func18974
                                $func21781
                                  callUserCallback @ index.js:1
```

- **Kanıt:** `WebSocket.send` çağrısının hemen altındaki WASM/JS köprüsü `_godot_js_wrapper_object_call`; onun hemen altındaki WASM fonksiyonu `$f56560`. Bu nedenle `$f56560`, bu kaydedilmiş gerçek gönderim çağrısında JavaScript WebSocket `send` metoduna giden doğrudan WASM köprü fonksiyonudur.
- **Önemli düzeltme:** Parça 019 değerlendirmesinde `$f56560` için “WebSocket gönderimiyle bağlantı kanıtlanmadı” denmişti. Bu ifade yalnızca statik WAT gövdesine dayanıyordu ve artık çalışma zamanı stack trace ile güncellenmelidir. `$f56560`'ın en az bir gerçek `/15001` gönderiminde kullanıldığı kanıtlandı.
- `$f56560` WAT gövdesi altı `i32` parametre alıyor; `$f576`, `$a.Af` ve `$f8080` çağrılarını içeriyor. `$a.Af` çağrısına sabit 458 ve 459 değerleri aktarılıyor. Stack trace, bu çağrının çalışma zamanında `_godot_js_wrapper_object_call` üzerinden `WebSocket.send` metoduna ulaştığını doğruluyor. 458/459 değerlerinin tam iç anlamı henüz bağımsız olarak çözülmedi.
- `ko_functions.txt` içinde `$f7421`, `$f2316`, `$f43550`, `$f9026` ve `$f56560` gövdeleri mevcut. Böylece stack trace'deki fonksiyon kimliklerinin statik WAT gövdeleriyle eşleştirilebildiği doğrulandı.
- `$f43550` gövdesinde durum/bağlantı alanlarını kontrol eden bir döngü bulunuyor; uygun kayıt bulunduğunda `$f2316` çağrılıyor. `$f2316` daha büyük bir işlem gövdesi ve kendi içinde çok sayıda doğrudan/dolaylı çağrı içeriyor. `$f7421` ise dolaylı fonksiyon tablosu çağrıları kullanıyor. Bu fonksiyonların üst seviye semantik isimleri henüz bilinmiyor; çağrı izindeki konumları kanıt, “paket şifreleyici” gibi etiketler ise şu aşamada kanıtsız olur.
- Stack'te `f9026 → f43550 → f2316 → f7421` dizisinin tekrarlanması, aynı callback/işlem yolunun iç içe çağrıldığını gösteriyor. Tek başına bunun ağ paketlerini parçaladığı, kuyrukladığı veya yeniden denediği sonucuna varılamaz.

### Gerçek WebSocket gönderimine verilen tampon

`çıktı.txt` içinde aynı `wss://play.mykoretro.com/tcp/127.0.0.1/15001?v=1` hedefine gönderilen üç örnek kayıt var. Her biri 28 byte:

```text
03 37 14 01 00 00 00 00 00 aa 55 0d 00 d8 10 d5 9b 91 58 ab c2 43 42 22 19 71 55 aa
03 4a 14 01 00 00 00 00 00 aa 55 0d 00 d9 10 d5 9b 91 58 ab 29 44 85 89 8c 45 55 aa
03 5d 14 01 00 00 00 00 00 aa 55 0d 00 de 10 d5 9b 91 58 ab 29 44 4c e4 ed 21 55 aa
```

- **Kanıt:** Bu 28 byte'lık değerler JavaScript `WebSocket.send` çağrısına verilen gerçek gönderim verileridir; dolayısıyla `$f56560` üzerinden geçen çağrının hedefi yalnızca soyut bir host-call değil, oyun istemcisinin `/15001` WebSocket gönderimidir.
- **Yorum:** Verinin başındaki 9 byte'lık bölüm ile `AA 55 ... 55 AA` çerçeve benzeri bölüm ayrı ayrı incelenmeye değer. Ancak yalnızca bu örneklerden ilk 9 byte'ın anlamı, iç çerçevenin opcode/uzunluk alanları veya şifrelemenin nerede yapıldığı kesinleştirilemez.
- Bu kayıtlar gönderim tamponunun WebSocket'e verildiği son noktayı gösterir; şifreleme öncesindeki orijinal oyun paketi tamponunu gösterdiği henüz kanıtlanmış değildir.

### Güncellenmiş sonuç

- **Kanıtlandı:** `$f56560 → _godot_js_wrapper_object_call → WebSocket.send` çalışma zamanı bağlantısı; gerçek `/15001` gönderimi; 28 byte'lık gönderim örnekleri.
- **Kısmen eşleştirildi:** `$f9026 → $f43550 → $f2316 → $f7421 → $f56560` gönderim stack'indeki WASM fonksiyon zinciri. Statik gövdeler mevcut; her fonksiyonun veri üzerindeki kesin rolü henüz adlandırılmadı.
- **Henüz kanıtlanmadı:** Gönderim tamponunun hangi fonksiyonda oluşturulduğu; şifreleme/obfuscation dönüşümünün nerede yapıldığı; şifreleme öncesi ve sonrası bellek adresleri; gelen yöndeki WebSocket verisinin çözülme ve paket ayrıştırma zinciri.
- **Öncelikli sonraki analiz:** `$f56560` giriş parametrelerinin çalışma anında aldığı değerleri ve bellek işaretçilerini belirlemek; `$a.Af` importunun JS köprü implementasyonundaki argüman düzenini çıkarmak; `$f7421`, `$f2316`, `$f43550`, `$f9026` arasındaki tampon işaretçisi/uzunluk aktarımını izlemek. Ardından aynı yöntem gelen WebSocket yönüne uygulanmalı.


## Üçüncü aşama — `$f56560` → `$a.Af` argüman eşlemesi ve dönüştürme callback'i

- İnceleme tarihi: 2026-12-08
- Bu ek, önceki WAT/çalışma zamanı bulgularını tekrar taramadan, `$f56560` gövdesindeki host-call argüman düzenini ve daha önce DevTools'ta yakalanan değerleri eşleştirir.
- Bu aşamada kullanıcı tarafından sağlanan WAT inceleme bulguları esas alınmıştır. Sekiz argümanlık eşleme aşağıdaki şekildedir:

| `$a.Af` parametresi | WAT'tan gelen değer | Eşlenen anlam |
|---|---|---|
| 1 | `$p1 + 164` alanından okunan değer | JavaScript nesne ID'si |
| 2 | `$f576` ile hazırlanan metin | Metot adı |
| 3 | `$p3` | Argüman sayısı |
| 4 | `$p4` | Argüman dizisinin WASM bellek adresi |
| 5 | `458` | Argüman dönüştürme callback'i |
| 6 | `$l6 + 24` | Exchange alanı |
| 7 | `$l6 + 16` | Lock alanı |
| 8 | `459` | Lock serbest bırakma callback'i |

### Kanıtlanmış eşleşmeler

- Önceden kaydedilmiş DevTools değerleri, bu argüman düzeniyle örtüşüyor: nesne ID `5`, metot `"send"`, argüman sayısı `2`, argüman dizisi adresi `11303528`, callback ID `458`, exchange adresi `11303224`, lock adresi `11303216` ve serbest bırakma callback ID `459`.
- `$f56560`, daha önce kaydedilen gerçek çalışma zamanı çağrı zincirinde `_godot_js_wrapper_object_call` üzerinden `WebSocket.send()` metoduna ulaşan WASM köprüsüdür.
- `p3` JavaScript çağrısına sunulan argüman dizisinin adresini (`p_args`), `p4` ise argüman sayısını (`p_argc`) taşır. Bu nedenle `11303528` doğrudan gönderim byte tamponu olarak sınıflandırılmamalıdır.
- `458` ve `459`, gönderilen oyun verisinin kendisi değildir; sırasıyla dönüştürme ve lock serbest bırakma callback kimlikleri olarak aktarılır.
- `$f576`, metot adının hazırlanmasıyla ilişkili Unicode kod noktası → UTF-8 bayt dönüşümünü yapar. Bu işlem, oyun paketinin şifrelendiğine dair kanıt değildir.
- `$f43550` gövdesinde `call $f2316` doğrudan bulunduğundan, bu iki fonksiyon arasındaki bağlantı yalnızca çalışma zamanı stack'ine dayanmamaktadır; WAT çağrı talimatıyla da doğrulanmıştır.

### Henüz çözülemeyen veri akışı

- `p_args = 11303528`, JavaScript çağrı argümanlarının bulunduğu dizinin adresidir. Bu adresin içindeki iki argümanın gerçek türü, iç içe işaretçileri ve gönderim verisine nasıl dönüştüğü henüz statik olarak çıkarılmadı.
- Callback ID `458`'in hangi callback gövdesine eşlendiği ve callback'in argüman dizisini hangi kurallarla açtığı henüz çözülmedi. “Dönüştürme callback'i” rolü çağrı düzenindeki konumuna dayanır; callback'in gerçek veri dönüşüm algoritması bu bulguyla tek başına kanıtlanmış değildir.
- WebSocket'e verilen son byte tamponunun adresi ve uzunluğu ile `p_args` içindeki argüman(lar) arasında doğrudan bellek/veri akışı bağlantısı henüz kurulmadı.
- Şifreleme veya başka bir veri dönüşümünün hangi fonksiyonda gerçekleştiği, şifreleme öncesi ve sonrası tamponlar karşılaştırılmadan belirlenmiş sayılmaz.

### Durum sınıflandırması

- **Kanıtlanmış:** `$f56560`'ın JavaScript host-call köprüsü olması; `$a.Af` çağrısının sekiz argüman düzeni; `p3`'ün argüman sayısı ve `p4`'ün argüman dizisi adresi olması; `458`/`459` callback kimliklerinin gönderim byte'ları olmaması; `$f43550` gövdesindeki doğrudan `call $f2316`.
- **Kuvvetle muhtemel:** `$f576` çıktısının `send` metot adını hazırlayan UTF-8 metni olması; `$l6 + 24` ve `$l6 + 16` alanlarının exchange/lock durumunu taşıması. Bu alanların daha ileri semantiği ilgili callback gövdeleriyle doğrulanmalıdır.
- **Henüz çözülememiş:** Callback `458`'in uygulaması ve argümanları açma biçimi; `p_args` içindeki gerçek gönderim verisine giden işaretçi/uzunluk; WASM içindeki son WebSocket tamponunun adresi/uzunluğu; şifreleme öncesi-sonrası veri noktaları; inbound WebSocket → oyun paketi çözümleme zinciri.

### Sonraki statik inceleme hedefi

- WAT içinde callback ID `458`'in fonksiyon tablosu/indirect-call eşlemesini bul; callback gövdesini ve aldığı parametreleri çıkar.
- `p_args` adresindeki iki argümanın oluşturulduğu ve callback `458` tarafından tüketildiği veri akışını izle. Özellikle `WebSocket.send`'e verilen JavaScript değerinin nerede üretildiğini ve byte dizisine/string'e nasıl dönüştüğünü kanıtla.
- Bu bağlantı kurulmadan `p_args` adresini gerçek gönderim tamponu olarak adlandırma ve şifreleme konumunu kesinleştirme.
- Bu aşama için yeni DevTools breakpoint'i veya yeni WAT dökümü gerekli görülmüyor; önce mevcut WAT içindeki callback ve çağıran ilişkileri statik olarak çözülmeli.


## Dördüncü aşama — Callback 458 ve gerçek gönderim tamponunun ayrıştırılması

- İnceleme tarihi: 2026-12-08
- Bu ek, üçüncü aşamadaki callback/argüman eşlemesini düzeltir ve henüz kanıtlanmamış bellek adreslerini açıkça ayırır.
- Önceki bölümde geçen `11303528` değeri önceki DevTools gözlemine aittir. Bu aşamada ayrıca bildirilen `11312504` değeri de gerçek gönderim tamponu olarak kabul edilmemelidir.

### Kesin düzeltme: `11312504` = `p_args`

- `11312504`, `$a.Af` çağrısında JavaScript metoduna sunulan argüman dizisinin (`p_args`) WASM bellek adresidir.
- Bu adres, argüman dizisinin başlangıcını gösterir; içindeki ikinci Variant'ın tuttuğu veri alanı veya `WebSocket.send()` metoduna verilen gerçek byte tamponu olduğu kanıtlanmış değildir.
- Dolayısıyla `11312504` için “gerçek gönderim tamponunun adresi” ifadesi kullanılmamalıdır.
- Önceki sekiz parametreli `$a.Af` eşlemesi ve callback kimlikleri hakkındaki sonuçlar korunur: `458` dönüştürme callback'i, `459` lock serbest bırakma callback'idir. Callback kimliği, gönderim verisinin kendisi değildir.

### Öncelikli hedef: callback 458

İzlenecek veri akışı şu sırayla kurulmalıdır:

1. Callback ID `458`'in WASM fonksiyon tablosundaki gerçek fonksiyon eşlemesini bul.
2. Eşlenen fonksiyonun parametrelerini ve `call_indirect` çağrı noktasındaki imzasını çıkar.
3. Callback'in `p_args` içindeki ikinci Variant'ı nasıl okuduğunu belirle: Variant tür etiketi, payload alanı, olası nesne/byte-array işaretçisi ve uzunluk alanı ayrı ayrı izlenmeli.
4. İkinci Variant'ın JavaScript tarafında hangi değere dönüştürüldüğünü ve bu değerin `WebSocket.send()` çağrısına nasıl verildiğini takip et.
5. Son olarak `_godot_js_websocket_send` katmanına ulaşan `p_buf` ve `p_buf_len` değerlerini aynı veri akışına bağla.

### Şu anki kanıt durumu

- **Kesin:** Callback ID `458`, `$a.Af` çağrısında beşinci parametre olarak veriliyor; `11312504` ise `p_args` adresidir, gerçek gönderim tamponu adresi değildir.
- **Kesin:** `$f56560` → `_godot_js_wrapper_object_call` → `WebSocket.send()` çalışma zamanı köprüsü ve önceki bölümdeki sekiz argüman eşlemesi geçerlidir.
- **Henüz çözülmedi:** Callback 458'in gerçek WASM fonksiyon eşlemesi/gövdesi; ikinci Variant'ın türü ve payload düzeni; Variant içeriğinin gerçek gönderim verisine dönüşümü; `_godot_js_websocket_send` için `p_buf` ve `p_buf_len`; gerçek gönderim tamponunun WASM bellek adresi ve uzunluğu.
- **Henüz çıkarılamaz:** `p_args` adresinden tek başına gerçek gönderim tamponu, şifreleme öncesi/sonrası veri veya paket oluşturma noktası.

### Sonraki inceleme noktası

Önce `$f6705` gövdesi incelenmeli. Bu fonksiyonun `p_args` içindeki ikinci Variant'ı nasıl açtığı ve `call_indirect` ile hangi dönüşüm fonksiyonunu çağırdığı belirlenmeli. Ardından callback 458 eşlemesi, Variant payload'ı ve `_godot_js_websocket_send(p_buf, p_buf_len)` parametreleri tek bir kanıt zincirinde birleştirilmeli. Bu adımlar tamamlanana kadar gerçek tampon adresi/uzunluğu bilinmiyor olarak kalmalıdır.


## Beşinci aşama — Callback 458'in fonksiyon tablosu eşlemesi

- İnceleme tarihi: 2026-12-08
- İncelenen kaynaklar: `index_wat_part_003.wat` (tam dosya; `$f6705` gövdesi) ve `index_wat_part_021.wat` (tam dosya; `$e0` element/fonksiyon tablosu).
- Önceki aşamadaki öncelikli soru olan callback ID `458`'in WASM fonksiyon karşılığı çözüldü.

### Kesin eşleme: tablo indeksi 458 → `$f6705`

- `index_wat_part_021.wat` içinde `(elem $e0 (i32.const 1) func ...)` element segmenti bulundu.
- Segmentin başlangıç tablo indeksi 1'dir. Segmentteki fonksiyon sıralaması sayıldığında `$f6705`, doğrudan tablo indeksi **458** konumundadır.
- Böylece `$f56560` tarafından `$a.Af` çağrısına beşinci argüman olarak verilen callback ID `458`, WASM tablo girdisi `$f6705` ile eşleşir.
- `$f6705` imzası: dört `i32` parametre ve `i32` dönüş değeri (`$t10`).
- Bu eşleme, yalnızca fonksiyon adına benzerlikten çıkarılmadı; WAT element segmentindeki gerçek sıralama ve başlangıç indeksi üzerinden hesaplandı.

### `$f6705` Variant dönüştürme davranışı

Fonksiyonun başlangıcında:

```wat
local.get $p0
local.get $p1
i32.const 2
i32.shl
i32.add
i32.load
local.tee $p0
i32.load
local.tee $p1
i32.const 1
i32.sub
br_table $B5 $B4 $B3 $B2 $B1
```

- `$p1` indeksi, `$p0` taban adresinden 4 byte'lık adımla bir Variant işaretçisi seçmek için kullanılır.
- Seçilen işaretçinin gösterdiği yapının ilk `i32` alanı okunur ve tür ayrımına sokulur.
- Gövdedeki açık dallar tür 1, 2, 3 ve 4 için ayrı dönüşüm uygular: boolean, integer, float ve string.
- Tür 4 dalında `$f442` ve `$f576` çağrılarıyla metin/string oluşturma yolu görülür.
- Diğer türlerde varsayılan dala gidilir. Bu dalda tür 24 için nesne alanı okunur ve nesnenin sanal fonksiyon tablosundaki offset 52 üzerinden `call_indirect` yapılır; ardından nesne içindeki offset 164 alanı okunur.
- Bu davranış, `$f6705`'in argüman dizisinden seçilen Variant'ı türüne göre dönüştüren callback olduğunu destekler.

### Sınırlar ve henüz bilinmeyenler

- **Kesin:** Callback ID 458'in tablo indeksi 458'deki fonksiyon karşılığı `$f6705)'tir.
- **Kesin:** `$f6705`, `$p0) taban adresi ve `$p1) indeksini kullanarak Variant işaretçisi seçer; Variant tür alanını okuyup tür bazlı dallanır.
- **Kesin:** String dalı ve tür 24 nesne dalı WAT gövdesinde açıkça görülür.
- **Henüz bilinmiyor:** `WebSocket.send()` çağrısındaki ikinci argümanın çalışma anındaki gerçek Variant türü; tür 24 dalında çağrılan somut sanal fonksiyon hedefi; dönüştürülmüş JS değerinin byte tamponuna veya string'e dönüşümünün sonraki aşaması; `_godot_js_websocket_send` için `p_buf` ve `p_buf_len`.
- `$f6705)'in tür dalları tek başına ikinci argümanın kesinlikle String, PackedByteArray veya başka bir tür olduğunu kanıtlamaz. Özellikle çalışma anında hangi dalın çalıştığına dair veri olmadan bu konuda sonuç yazılmamalıdır.
- `11312504) hâlâ yalnızca `p_args` adresidir; gerçek gönderim tamponu olarak sınıflandırılmaz.

### Sonraki hedef

1. `$f6705)'in dört parametresinin çağrı anındaki anlamını, özellikle `$p2) ve `$p3`'ün çıktı/değer alanlarını, callback çağrı sözleşmesi üzerinden kesinleştir.
2. İkinci Variant'ın tür alanını ve payload alanını izle; tür 24 dalı çalışıyorsa vtable offset 52'deki gerçek fonksiyon indeksini ve hedefini çöz.
3. Callback'in ürettiği JavaScript değerini `_godot_js_websocket_send)'e kadar izle. Aradaki JS wrapper dönüşümünü ve son `p_buf`/`p_buf_len` değerlerini bağlamadan gerçek gönderim tamponu adresi/uzunluğu açıklanmış sayılmaz.

## Altıncı aşama — callback 458: Variant → JavaScript proxy dönüşümü

- İnceleme tarihi: 2026-12-08.
- İncelenenler: index_wat_part_003.wat (f6705, satır 608347), index_wat_part_021.wat (e0 element tablosu) ve Godot 4.5-stable kaynak kodundaki javascript_bridge_singleton.cpp, library_godot_javascript_singleton.js, object.h, library_godot_websocket.js ve emws_peer.cpp.
- Bu aşamada callback'in görevi ve tür 24 dalındaki sanal çağrı, Godot kaynak koduyla birebir eşleştirildi.

### Kesin eşleme: f6705 = JavaScriptObjectImpl::_variant2js

WAT imzası dört i32 parametre ve i32 dönüş değeridir. Godot 4.5-stable C++ imzası ise _variant2js(const void **p_args, int p_pos, godot_js_wrapper_ex *r_val, void **p_lock) şeklindedir. Parametre eşlemesi:

| WAT | C++ | Görev |
|---|---|---|
| p0 | p_args | Variant işaretçilerinden oluşan argüman dizisinin taban adresi |
| p1 | p_pos | Dönüştürülecek argümanın sıfır tabanlı indeksi |
| p2 | r_val | Dönüştürülen değerin yazıldığı godot_js_wrapper_ex exchange alanı |
| p3 | p_lock | Geçici kaynakların serbest bırakılması için lock işaretçisinin çıktı adresi |

- WAT'taki p0 + p1*4 ve i32.load işlemleri, C++ kaynağındaki args[p_pos] erişimiyle eşleşir.
- Variant'ın ilk i32 alanı tür kodudur; fonksiyon BOOL, INT, FLOAT, STRING ve OBJECT dallarını seçer.
- p3 gönderim tamponu, argüman sayısı veya ikinci JS argümanı değildir. STRING dalında oluşturulan geçici CharString'ın sahiplik/serbest bırakma işaretçisini taşır. OBJECT dalında kullanılmaz.
- p2, byte tamponunun adresi değil; tür dönüşümünün sonuç değerini taşıyan exchange yapısının adresidir.

### Tür 24 dalındaki call_indirect hedefi

- t4 imzası (i32, i32) -> i32 şeklindedir.
- WAT, Variant içindeki Object işaretçisini alır; nesnenin vtable işaretçisinin +52 alanından fonksiyon indeksini okuyarak call_indirect yapar. İkinci argüman 4815788 sabitidir.
- Godot 4.5-stable kaynak kodunda OBJECT dalı Object::cast_to<JavaScriptObject>(v->operator Object *()) çağrısını yapar.
- Aynı sürümün object.h dosyasında Object::cast_to<T>, p_object->is_class_ptr(T::get_class_ptr_static()) kontrolünü yapar. GDSOFTCLASS makrosu is_class_ptr(void *) metodunu sanal metot olarak tanımlar/override eder.
- Bu nedenle WAT'taki vtable +52 çağrısı, is_class_ptr(JavaScriptObject::get_class_ptr_static()) sınıf kontrolüdür. 4815788, kontrolün ikinci argümanı olan sınıf işaretçisi sabitidir.
- Çağrının somut WASM fonksiyon indeksi nesnenin dinamik sınıfına bağlıdır. Statik WAT'tan tek bir sabit fN hedefi vermek doğru değildir; çözülen sanal metot semantiği is_class_ptr'tır.
- Kontrol başarılıysa WAT nesnenin +164 alanındaki 32 bit değeri okur. C++ kaynağında bu alan JavaScriptObjectImpl::_js_id üyesidir. Başarısızsa sonuç sıfırdır. Bu değer p2 exchange alanına yazılır.

**Sonuç:** Tür 24 dalı, Variant içindeki Object'in JavaScriptObject olup olmadığını denetler; öyleyse ona karşılık gelen JavaScript proxy ID'sini üretir. Bu dal oyun nesnesinin rastgele bir alanını okumaz.

### Callback çıktısının gerçek JavaScript değerine dönüşmesi

Godot 4.5-stable library_godot_javascript_singleton.js içindeki godot_js_wrapper_object_call şu sırayı izler:

1. p_convert_callback fonksiyonunu alır.
2. Her argüman indeksi için convert(p_args, i, p_exchange, p_lock) çağırır.
3. Dönüş türü ve exchange içeriğini GodotJSWrapper.variant2js(type, p_exchange) ile JS değerine çevirir.
4. Lock doluysa freeLock çağırır.
5. Son olarak obj[method](...args) çağrısını yapar.

JS tarafındaki variant2js tür 24 dalı, exchange içindeki i64 proxy ID'sini GodotJSWrapper.get_proxied_value(...) ile gerçek JavaScript nesnesine çözer. Böylece callback 458'in ürettiği sonuç, yalnızca sayısal ID olarak kalmaz; hedef metodun argümanı olan gerçek JS nesnesine dönüşür. Bu, daha önce gözlenen f56560 → _godot_js_wrapper_object_call → WebSocket.send() zinciriyle uyumludur.

### Önemli ayrım: godot_js_websocket_send ayrı bir yoldur

Godot 4.5-stable modules/websocket/library_godot_websocket.js içindeki godot_js_websocket_send(p_id, p_buf, p_buf_len, p_raw), WASM heap'inden p_buf/p_buf_len kullanarak byte kopyalar ve GodotWebSocket.send çağırır. modules/websocket/emws_peer.cpp içindeki EMWSPeer::_send bu yolu kullanır.

Bu, JavaScriptObjectImpl::callp → godot_js_wrapper_object_call → obj[method](...args) yolundan farklıdır. Mevcut çalışma zamanı stack'i doğrudan JavaScript nesnesinin send metoduna giden wrapper-object-call yolunu gösterdiği için godot_js_websocket_send içindeki p_buf/p_buf_len, bu çağrının tampon adresi/uzunluğu olarak kabul edilmemelidir.

### Güncellenmiş kanıt durumu

- **Kesin:** Callback 458, e0 element segmentindeki tablo indeksi 458'e karşılık gelen f6705 fonksiyonudur.
- **Kesin:** f6705, JavaScriptObjectImpl::_variant2js callback'idir; p0=p_args, p1=p_pos, p2=r_val, p3=p_lock.
- **Kesin:** Tür 24 dalındaki sanal çağrı Object::cast_to<JavaScriptObject> için is_class_ptr(JavaScriptObject::get_class_ptr_static()) kontrolüdür; başarılıysa _js_id exchange alanına yazılır.
- **Kesin:** JS wrapper, callback çıktısını variant2js ile gerçek JS proxy nesnesine dönüştürüp obj[method](...args) çağrısına verir.
- **Kesin:** godot_js_websocket_send, EMWSPeer tarafından kullanılan ayrı WebSocket gönderim yoludur; wrapper-object-call yolu ile karıştırılmamalıdır.
- **Henüz bilinmiyor:** WebSocket.send çağrısındaki her argümanın gerçek çalışma zamanı Variant türü; gönderi verisinin STRING mi yoksa JavaScriptObject mı olduğu.
- **Henüz bilinmiyor:** OBJECT ise proxy ID'nin hangi gerçek JS nesnesine çözüldüğü ve nesnenin ArrayBuffer/TypedArray olup olmadığı.
- **Henüz belirlenmedi:** Native WebSocket.send metoduna verilen JS değerinin içerik baytları ve varsa backing buffer'ın WASM bellek adresi/uzunluğu. Bunlar p_args taban adresinden veya ayrı godot_js_websocket_send API'sinden çıkarılamaz.

### Sonraki hedef

1. Önceden yakalanan p_args adresindeki her Variant'ın tür etiketini ve payload'ını çalışma zamanı verisiyle doğrula.
2. Tür 24 ise _js_id değerinin JS proxy tablosunda hangi nesneye çözüldüğünü belirle; nesnenin türünü kanıtla.
3. Nesne bir ArrayBuffer/TypedArray ise backing-store başlangıcını ve uzunluğunu JS nesnesiyle ilişkili bellek verisinden çıkar. Bu eşleme kurulmadan gerçek gönderim tamponu adresi ve uzunluğu raporlanmamalıdır.

### Kaynak bağlantıları

- [WAT parça 003 — f6705](https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_003.wat)
- [WAT parça 021 — e0 fonksiyon tablosu](https://github.com/desteklocus-hue/deneme2/blob/main/index_wat_part_021.wat)
- [Godot 4.5-stable — javascript_bridge_singleton.cpp](https://github.com/godotengine/godot/blob/4.5-stable/platform/web/javascript_bridge_singleton.cpp)
- [Godot 4.5-stable — library_godot_javascript_singleton.js](https://github.com/godotengine/godot/blob/4.5-stable/platform/web/js/libs/library_godot_javascript_singleton.js)
- [Godot 4.5-stable — object.h](https://github.com/godotengine/godot/blob/4.5-stable/core/object/object.h)
- [Godot 4.5-stable — library_godot_websocket.js](https://github.com/godotengine/godot/blob/4.5-stable/modules/websocket/library_godot_websocket.js)
- [Godot 4.5-stable — emws_peer.cpp](https://github.com/godotengine/godot/blob/4.5-stable/modules/websocket/emws_peer.cpp)


## Yedinci aşama — Variant türü, JS proxy nesnesi ve backing store sınırı

- İnceleme tarihi: 2026-12-08
- İncelenen kaynak: `index_wat_part_003.wat`, `$f6705` gövdesi (yaklaşık satır 608347; hedefli alınan aralık 608330–608620) ve bu rapordaki altıncı aşama.
- İnceleme kapsamı yalnızca istenen üç bağlantıdır. Önceden doğrulanmış callback eşlemesi ve Godot JS köprü akışı baştan ele alınmamıştır.

### 1. Variant tür kodunun okunduğu yer kesinleşti

`$f6705` başındaki WAT dizisi:

```wat
local.get $p0
local.get $p1
i32.const 2
i32.shl
i32.add
i32.load
local.tee $p0
i32.load
local.tee $p1
i32.const 1
i32.sub
br_table $B5 $B4 $B3 $B2 $B1
```

- `p0 + (p1 * 4)` adresinden 32 bit Variant işaretçisi okunur.
- Bu işaretçinin gösterdiği Variant yapısının ilk 32 bit alanı okunur; okunan değer tür kodudur.
- Tür kodundan 1 çıkarılarak `br_table` dallanmasına girilir.
- Gövdenin dalları tür 1 (boolean), 2 (integer), 3 (float) ve 4 (string) için ayrı dönüşüm yapar.
- Varsayılan dalda tür kodu 24 değilse fonksiyon dönüşüm sonucu olarak tür kodunu/varsayılan exchange değerini döndürür. Tür 24 ise OBJECT yolu işletilir.

**Kesin sonuç:** Variant tür etiketi, seçilen Variant nesnesinin başlangıcındaki ilk `i32` alanıdır. İkinci argümanın türünü belirlemek için runtime'da bu alanın gerçek değerinin okunması yeterlidir; statik WAT yalnızca okuma ve dallanma mekanizmasını kanıtlar.

**Henüz bilinmiyor:** Gerçek `WebSocket.send()` çağrısında `p_pos=1` için okunan tür kodunun 4 mü, 24 mü (veya başka bir kod mu) olduğu. WAT sabit bir tür değeri yüklemiyor; tür kodunu Variant belleğinden okuyor. Bu nedenle gerçek çağrı türü statik incelemeyle belirlenemez.

### 2. Tür 24 dalında JS proxy ID'sine giden yol

WAT'taki OBJECT dalının kritik kısmı:

```wat
local.get $p1
i32.const 24
i32.ne
br_if $B0
block $B9
  local.get $p0
  i32.load offset=16
  local.tee $p0
  i32.eqz
  br_if $B9
  local.get $p0
  i32.const 4815788
  local.get $p0
  i32.load
  i32.load offset=52
  call_indirect $Uf (type $t4)
  i32.eqz
  br_if $B9
  local.get $p0
  i64.load32_s offset=164
  local.set $l6
end
local.get $p2
local.get $l6
i64.store
i32.const 24
local.set $p1
```

- Variant içindeki Object işaretçisi `offset=16` alanından alınır.
- Nesnenin vtable'ındaki `offset=52` sanal metodu, `4815788` sınıf işaretçisi argümanıyla çağrılır.
- Önceki aşamada Godot 4.5-stable kaynak koduyla eşleştirilen semantik, `Object::cast_to<JavaScriptObject>` içindeki `is_class_ptr(JavaScriptObject::get_class_ptr_static())` kontrolüdür.
- Kontrol başarılıysa nesnenin `offset=164` alanındaki 32 bit değer okunur ve exchange alanına yazılır. Önceki kaynak eşlemesi bu alanı `JavaScriptObjectImpl::_js_id` olarak tanımlar.
- JS wrapper tarafında tür 24 dönüşümü, bu proxy ID'sini `GodotJSWrapper.get_proxied_value()` üzerinden gerçek JavaScript değerine çözer.

**Kesin sonuç:** Tür 24, doğrudan bir ArrayBuffer veya TypedArray anlamına gelmez. Tür 24 yalnızca Godot `JavaScriptObject` proxy'sini ve onun `_js_id` değerini üretir. Proxy ID'nin gerçek JS değerinin hangi constructor'a ait olduğu WAT içinden okunamaz.

**Henüz bilinmiyor:** Gerçek çağrıda tür 24 dalının çalışıp çalışmadığı; çalışıyorsa `_js_id` değeri ve `get_proxied_value()` sonucunun constructor türü.

### 3. Backing store ve WASM heap ilişkisi

Statik WAT, JavaScript proxy tablosunun çalışma anındaki içeriğini veya `get_proxied_value()` sonucunu içermez. Dolayısıyla aşağıdakiler statik kaynaklardan çıkarılamaz:

- Nesnenin `ArrayBuffer`, `Uint8Array`, başka bir TypedArray, `DataView`, `Blob` veya `string` olması.
- TypedArray/DataView ise `buffer`, `byteOffset` ve `byteLength` değerleri.
- ArrayBuffer ise `byteLength`.
- Nesnenin backing store'unun `Module.HEAPU8.buffer` ile aynı ArrayBuffer olup olmadığı.

Bu nedenle herhangi bir WASM adresi, byte uzunluğu veya heap eşitliği sonucu raporlanmamıştır.

Runtime doğrulaması için, yalnızca `get_proxied_value()` sonucundaki gerçek nesne üzerinde şu alanlar gözlenmelidir:

- `value.constructor?.name`
- `value instanceof ArrayBuffer`
- `ArrayBuffer.isView(value)`
- TypedArray/DataView ise `value.buffer`, `value.byteOffset`, `value.byteLength`
- ArrayBuffer ise `value.byteLength`
- `value.buffer === Module.HEAPU8.buffer` (ArrayBuffer nesnesi doğrudan ise `value === Module.HEAPU8.buffer`)

Bu gözlem, nesnenin gerçek proxy çözümlemesinden sonra yapılmalıdır. `p_args` adresi, Variant işaretçisi veya `_js_id` tek başına backing-store adresi/uzunluğu değildir. Ayrıca `buffer === Module.HEAPU8.buffer` eşitliği tek başına TypedArray'ın başlangıç adresini vermez; görünümün `byteOffset` değeri de gereklidir.

### Güncellenmiş kanıt tablosu

| Hedef | Statik olarak kanıtlanan | Runtime gerektiren |
|---|---|---|
| Variant türü | Tür kodunun Variant başlangıcındaki ilk `i32` alanından okunduğu; 4 ve 24 dallarının ayrıldığı | Gerçek gönderim çağrısında `p_pos=1` için okunan tür kodu |
| JS nesnesi | Tür 24 dalının JavaScriptObject sınıf kontrolü yaptığı ve başarılı durumda `_js_id` değerini exchange alanına yazdığı | Gerçek `_js_id`, `get_proxied_value()` sonucu ve constructor türü |
| Backing store | WAT'ta gerçek JS backing store'a giden adres/uzunluk bağı bulunmadığı | `buffer`, `byteOffset`, `byteLength` ve WASM heap buffer eşitliği |

### Sonuç ve çalışma kuralı

- **Statik olarak çözüldü:** Variant tür alanının yeri ve okuma biçimi; tür 4 ve tür 24 dallarının ayrımı; tür 24'ün JavaScriptObject proxy ID'sine giden yolu.
- **Runtime ile doğrulanacak:** Gerçek gönderim argümanının türü; varsa proxy ID ve çözümlenen JS nesnesinin constructor türü; backing store alanları ve WASM heap ile ilişkisi.
- **Bilinmiyor olarak kalacak:** Runtime gözlemi olmadan gerçek gönderim tamponunun adresi, uzunluğu veya heap içindeki konumu.
- Bu aşamada herhangi bir tahmini adres/uzunluk eklenmemiştir. Önceki aşamalarda belirtilen `p_args` adresleri yalnızca Variant işaretçileri dizisinin adresidir; gönderim byte tamponu olarak yeniden sınıflandırılmamıştır.


## Sekizinci aşama — Gerçek WebSocket.send argümanları ve Base64 payload

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Kullanıcının Chrome DevTools çalışma zamanı gözlemleri. Debugger, `_godot_js_wrapper_object_call` içinde `const res = obj[method](...args);` satırında durduruldu; aynı çağrı çerçevesinin yerel değişkenleri ve Variant belleği okundu.
- Bu aşama tek bir gözlemlenmiş gönderim çağrısını belgeliyor; bütün paket/gönderim türlerine genellenmemelidir.

### 1. Çağrı ve Variant türleri

Gözlemlenen wrapper yerel değişkenleri:

| Alan | Değer |
|---|---:|
| `method` | `"send"` |
| `p_argc` | `2` |
| `p_convert_callback` | `458` |
| `p_args` | `11309624` |
| `p_id` | `5` |
| `p_exchange` | `11309320` |
| `p_lock` | `11309312` |

`p_args`, iki Variant işaretçisini tutan argüman dizisinin taban adresidir; gönderim payload tamponu değildir. Bellek okuması:

```javascript
const base = 11309624 >>> 2;
[0, 1].map(i => {
    const variantPtr = Module.HEAPU32[base + i];
    const typeCode = Module.HEAPU32[variantPtr >>> 2];
    return { argument: i, variantPtr, typeCode };
});
```

Çalışma zamanı sonucu:

| Argüman | Variant işaretçisi | Tür kodu | Godot Variant türü |
|---|---:|---:|---|
| 0 | `11309432` | `2` | INTEGER |
| 1 | `11309600` | `4` | STRING |

Bu, bu özel çağrıda ikinci argümanın tür 24 OBJECT olmadığını; tür 4 STRING dalından geçtiğini kesinleştirir. Tür 24 proxy yolu bu çağrının ikinci argümanı için kullanılmamıştır.

### 2. Dönüştürülmüş JavaScript argümanları

Aynı `_godot_js_wrapper_object_call` çerçevesinde `obj[method](...args)` satırından hemen önce okunan yerel `args` dizisi:

| Argüman | Değer | JavaScript türü |
|---|---|---|
| 0 | `3` | `number` |
| 1 | `BNmkAAAAAAAA` | `string` |

Böylece Godot Variant → JavaScript dönüşümünden sonra çağrı şu biçimdedir:

```javascript
obj.send(3, "BNmkAAAAAAAA")
```

Önceki bir Console denemesinde başka bir çağrı çerçevesindeki `args` adına erişildiği için `undefined` görülmüştü. Bu sonuç kanıt olarak kullanılmadı. Yukarıdaki değerler doğru wrapper çağrı çerçevesinin `args` yerel değişkeninden alındı.

### 3. Socket gönderim uygulaması ve çözülmüş baytlar

Çalışma zamanında `obj.send` fonksiyonunun kaynak metni incelendi. Gözlenen uygulama:

```javascript
function (id, text) {
    var entry = sockets[id];
    if (entry && entry.ws.readyState === 1) {
        entry.txAt = performance.now();
        entry.ws.send(fromBase64(text));
        if (entry.ws.bufferedAmount > buffered) {
            buffered = entry.ws.bufferedAmount;
        }
    }
}
```

Bu nedenle bu çağrıda ilk argüman `3`, `sockets[id]` tablosundan socket girdisini seçmek için kullanılır. İkinci argüman Base64 metnidir; gerçek WebSocket'e verilen değer `fromBase64(text)` sonucudur.

Gözlenen Base64 ve çözümleme:

| Alan | Değer |
|---|---|
| Base64 metni | `BNmkAAAAAAAA` |
| Metin uzunluğu | 12 karakter |
| Çözülen uzunluk | 9 bayt |
| Hex baytlar | `04 d9 a4 00 00 00 00 00 00` |
| Ondalık baytlar | `[4, 217, 164, 0, 0, 0, 0, 0, 0]` |

Dolayısıyla bu tek çağrıda uygulamanın native `WebSocket.send()` metoduna verdiği payload, Base64 çözümünden çıkan 9 baytlık binary veridir. `"BNmkAAAAAAAA"` metninin kendisi WebSocket'e gönderilen payload değildir.

### 4. Kanıt sınırları

**Kesinleşenler:**
- Bu çağrıda callback 458, `p_pos=0` için INTEGER (2), `p_pos=1` için STRING (4) Variant dönüştürmüştür.
- Wrapper'ın dönüştürülmüş argümanları `[3, "BNmkAAAAAAAA"]` olmuştur.
- İncelenen `send(id, text)` uygulaması `sockets[id]` girdisini seçer ve `entry.ws.send(fromBase64(text))` çağırır.
- Bu örnekte Base64 çözümü 9 bayt üretmiştir: `04 d9 a4 00 00 00 00 00 00`.

**Henüz kanıtlanmayanlar:**
- `3` değerinin bu uygulamadaki socket tablosu indeksi olmasının ötesinde başka protokol anlamı.
- Bu 9 baytın oyun protokolündeki opcode/anlamı veya bir loot/chest komutuyla ilişkisi.
- Bu payload'ın WASM linear memory içindeki kaynak başlangıç adresi ve kaynak uzunluğu. Variant türünün STRING olması, JS tarafında Base64 metni üretildiğini gösterir; fakat string'in oluşturulduğu native byte kaynağının adresini tek başına vermez.
- Bu tek örneğin tüm WebSocket gönderimlerine genellenebilirliği; farklı çağrılar farklı Variant türleri veya payload biçimleri kullanabilir.
- Payload'ın hangi şifreleme/çerçeveleme aşamalarından geçtiği. Görülen fonksiyon yalnızca Base64 çözümlemesini ve WebSocket'e aktarımı kanıtlar; Base64 çözme işlemi şifre çözme olarak adlandırılmamalıdır.

### 5. Hedefe kalan işler ve öncelik

1. **Payload kaynağını geriye izleme:** `$f6705` STRING dalında üretilen metnin kaynağını, Variant string verisi ve `$f442`/`$f576` dönüşümleri üzerinden çağıran WASM koduna bağlamak; mümkünse orijinal byte dizisi/adres/uzunluğu belirlemek.
2. **Protokol anlamı:** 9 baytlık çözülmüş payload'ı oyun içi eylem ve inbound/outbound kayıtlarıyla eşleştirerek opcode/alan anlamını doğrulamak. Yalnızca ilk bayt veya tek örnek üzerinden isim vermemek.
3. **İstemciye ait taşıma durumunu koruma:** Socket girdisinin ve bağlantı/ACK/session durumunun oyun istemcisi tarafından yönetildiğini koruyarak KO_Tracker'ın yalnızca gözlem/komut orkestrasyonu yapacağı entegrasyon sınırını doğrulamak.
4. **Kapsamı genişletme:** Loot/chest ile ilgili gerçek bir işlem sırasında oluşan ilgili gönderimleri yakalayıp birden fazla örnek arasında ortak ve değişen alanları karşılaştırmak.

**Mevcut hedef durumu:** WASM → Godot JS wrapper → socket helper → native WebSocket.send hattı, tek bir gerçek çağrı için uçtan uca doğrulandı. Payload'ın Base64 çözümünden sonraki 9 baytı biliniyor. Ancak bu payload'ın WASM belleğindeki kaynak adresi/uzunluğu, oyun protokolündeki anlamı ve hedef loot/chest eylemine ait olup olmadığı henüz çözülmedi. Bu nedenle taşıma yolunu bulma hedefinde önemli ilerleme var; oyun komutunu güvenilir biçimde tanımlama ve istemciye ait normal stateful send yoluyla entegre etme hedefi henüz tamamlanmış değil.

## Dokuzuncu aşama — Loot/kutu akışı ve eşya alma sonuçlarının runtime doğrulaması

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Kullanıcının KO_Tracker çalışma zamanında oluşturduğu `loot_packet_log.txt` kayıtları ve PowerShell ile çıkarılan olay özetleri.
- Bu bölüm yalnızca gözlenen altı kutu akışını kaydeder; sonuç kodlarının semantiği kaynak kodla doğrulanmadıkça başarı/hata anlamı yüklenmemiştir.

### 1. Olay sayımları

Toplam günlük kayıt sayısı: 10.569.

| Olay türü | Sayı |
|---|---:|
| `key_received` | 1 |
| `myinfo` | 1 |
| `magic_process` | 260 |
| `movement` | 19 |
| `target_hp` | 14 |
| `loot_drop` | 6 |
| `bundle_open_request` | 6 |
| `bundle_contents` | 6 |
| `item_get_request` | 7 |
| `item_get_result` | 7 |

Altı `loot_drop` olayının bundle ID değerleri sırasıyla 682139, 682147, 682156, 682162, 682171 ve 682180'dir. Her biri için bir `bundle_open_request` ve bir `bundle_contents` olayı kaydedilmiştir.

### 2. Kutu içerikleri

Altı `bundle_contents` kaydının tümünde `result=0` gözlenmiştir. İçerik slotları:

| Bundle ID | Slot | Item ID | Amount |
|---:|---:|---:|---:|
| 682139 | 0 | 900000000 | 744 |
| 682147 | 0 | 900000000 | 677 |
| 682156 | 0 | 900000000 | 528 |
| 682162 | 0 | 900000000 | 617 |
| 682171 | 0 | 900000000 | 602 |
| 682180 | 0 | 900000000 | 691 |
| 682180 | 1 | 379111000 | 1 |

Bu gözlemde altı kutunun beşinde tek slot, son kutuda iki slot vardır. `900000000` item ID'si önceki analizde Gold olarak sınıflandırılmıştır. Altı içerik yanıtındaki Gold miktarlarının toplamı 3.859'dur.

### 3. Eşya alma istekleri ve sonuçları

Günlükte 7 `item_get_request` ve 7 `item_get_result` olayı vardır. İstek/sonuç eşleşmeleri bundle ID ve item ID üzerinden:

| Bundle ID | İstenen Item ID | Result kaydı: slot | Result kaydı: amount | Result kaydı: total_gold |
|---:|---:|---:|---:|---:|
| 682139 | 900000000 | 255 | 744 | 116720 |
| 682147 | 900000000 | 255 | 677 | 117397 |
| 682156 | 900000000 | 255 | 528 | 117925 |
| 682162 | 900000000 | 255 | 617 | 118542 |
| 682171 | 900000000 | 255 | 602 | 119144 |
| 682180 | 379111000 | 4 | 7 | 119144 |
| 682180 | 900000000 | 255 | 691 | 119835 |

Her `item_get_result` kaydında `result=1` gözlenmiştir. Bu rapor aşamasında `result=1` değerinin başarı anlamına geldiği henüz kaynak koddan doğrulanmamıştır; yalnızca ham gözlem olarak kaydedilmiştir.

### 4. Dikkat edilmesi gereken veri farkı

Bundle 682180 için `bundle_contents` slot 1 kaydında `item_id=379111000, amount=1` görülürken, aynı item ID için `item_get_result` kaydında `slot=4, amount=7` görülmüştür. Bu iki miktar farklıdır. Bunun protokol semantiği, miktar dönüşümü veya parser alan eşlemesi olup olmadığı mevcut kayıtlarla belirlenemez; fark korunmalı ve ayrıca incelenmelidir.

Ayrıca Gold alma sonuçlarında `slot=255` gözlenmiştir. Bu değer özel Gold slotu olabilir, ancak anlamı henüz kaynak kodla doğrulanmadığından kesin sınıflandırma yapılmamıştır.

### 5. Kesinleşenler ve açık sorular

**Gözlemle kesinleşenler:**
- Altı kutu için düşme, açma isteği ve içerik yanıtı ayrı olaylar halinde kaydedilmiştir.
- Altı içerik yanıtının her birinde `result=0` vardır.
- Beş kutuda bir içerik slotu, bir kutuda iki içerik slotu raporlanmıştır.
- Yedi eşya alma isteğinin yedi sonucu vardır.
- Son kutu için iki ayrı item alma isteği ve iki ayrı sonuç kaydı vardır.
- `item_get_request` kayıtları `bundle_id` ve `item_id` alanlarını; `item_get_result` kayıtları ayrıca `result`, `slot`, `amount` ve `total_gold` alanlarını içerir.

**Henüz doğrulanmayanlar:**
- `bundle_contents.result=0` ve `item_get_result.result=1` değerlerinin protokoldeki kesin anlamı.
- `slot=255` değerinin Gold için özel slot anlamına gelip gelmediği.
- Bundle 682180 içeriğindeki amount 1 ile alma sonucundaki amount 7 farkının nedeni.
- `total_gold` alanının tüm sonuçlarda hangi güncelleme/raporlama semantiğiyle üretildiği.
- Olayların doğru ayrıştırılmış olması dışında, bu logların ham paket baytlarıyla bire bir alan eşlemesi bu aşamada yeniden kanıtlanmış değildir.

### 6. Sıradaki inceleme

Öncelik, mevcut parser ve protokol okuma kodunda `item_get_result` için `result`, `slot`, `amount`, `total_gold` alanlarının nereden ve hangi sırayla okunduğunu incelemek; ardından `result=1` ve `slot=255` semantiğini kaynak/ham paket örneğiyle doğrulamaktır. Aynı incelemede `bundle_contents` slot 1 amount 1 ile `item_get_result` amount 7 farkının parser hatası mı yoksa sunucu yanıtı farkı mı olduğu ayrıştırılmalıdır.

### 7. Parser kaynak koduyla çapraz kontrol

İnceleme tarihi: 2026-12-08. Kaynak: `tracker.py`, `LiveAnalyzer._dispatch` (yaklaşık satır 965–1028), `update_character_display` (yaklaşık satır 2958–2968) ve otomatik toplama sayacı (yaklaşık satır 2841–2848).

- `item_get_result` için parser, `status = payload[1]` okur.
- Status `1`, `2` veya `5` ise sonuç gövdesi ayrıştırılır. Status 2 için minimum uzunluk 15; status 1 ve 5 için 17 bayttır.
- Status 1/5 dalında alanlar: `slot=payload[2]`; `item_id=uint32(payload[3..6])`; `amount=int16(payload[7..8])`; `total_gold=uint32(payload[9..12])`; `bundle_id=uint32(payload[13..16])`.
- Status 2 dalında `amount` alanı atlanır; `total_gold` payload offset 7'den, `bundle_id` offset 11'den okunur.
- Arayüz kodu yalnızca `result_code == 1` olduğunda “Eşya alındı” metnini üretir. Otomatik toplama sayacı ise 1, 2 ve 5 kodlarını toplanan eşya sayısına ekler.
- Bu, uygulamanın kendi kodundaki yorumlama/iş kuralını kanıtlar. Sunucu protokolünün bağımsız tanımı olarak sunulmamalıdır.

Kutu içeriği parser'ı opcode `0x24` için altı slotu `offset = 1 + index * 6` ile okur; her slotta `item_id=uint32`, `amount=int16` kullanır. Bundle ID payload offset 37'den, status offset 41'den okunur.

**Bir sonraki doğrulama:** `loot_packet_log.txt` içindeki `decoded_packets[].hex` alanlarından bundle 682180'e ait opcode `0x24` ve `0x26` payload'larını çıkarıp ham çözümlenmiş baytlarla bu offsetleri karşılaştır. Özellikle bundle içerik yanıtında slot 1 amount=1 ve item alma sonucunda amount=7 farkının iki ayrı gerçek payload'da da bulunduğunu doğrula. Böylece parser alan eşlemesi ile sunucunun iki farklı yanıtındaki değerler birbirinden ayrılabilir.


## Onuncu aşama — Kutu 682180 ham opcode 0x24/0x26 paketleriyle çapraz doğrulama

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Kullanıcının paylaştığı çözümlenmiş ham paket kayıtları (2026-12-08 11:39:44.742–11:39:45.989).
- Bu bölüm yalnızca verilen altı ham kaydı değerlendirir; farklı oturum veya tüm paket türlerine genellenmez.

### 1. Kutu açma isteği ve içerik yanıtı

Giden istek:

```text
24 c4 68 0a 00
```

- Opcode: `0x24`.
- Kutu ID baytları: `c4 68 0a 00` (little-endian uint32) = `682180`.
- Toplam uzunluk: 5 bayt.

Gelen içerik yanıtı:

```text
24 00 e9 a4 35 b3 02 58 c6 98 16 01 00 ... c4 68 0a 00 00
```

Parser'ın daha önce raporlanan altı slotlu düzeniyle eşleşen alanlar:
- Opcode `0x24`, durum/başlangıç baytı `00`.
- Slot 0: item ID baytları `00 e9 a4 35` = `900000000`; miktar `b3 02` = `691`.
- Slot 1: item ID baytları `58 c6 98 16` = `379111000`; miktar `01 00` = `1`.
- Bundle ID: `c4 68 0a 00` = `682180`.
- Ham kaydın toplam uzunluğu 42 bayttır.

Bu alanlar, logdaki `bundle_contents` için `682180`, Gold `691` ve `379111000 × 1` değerleriyle eşleşir.

### 2. İki giden eşya alma isteği

Giden paketler:

```text
26 c4 68 0a 00 58 c6 98 16
26 c4 68 0a 00 00 e9 a4 35
```

Her ikisi de 9 bayttır:
- İlk bayt `0x26`: item alma isteği opcode'u.
- Sonraki dört bayt `c4 68 0a 00`: bundle ID `682180`.
- Sonraki dört bayt ilk istekte `58 c6 98 16` = `379111000`; ikinci istekte `00 e9 a4 35` = `900000000`.

Bu, aynı kutu için iki farklı item ID ile iki ayrı istek gönderildiğini ham bayt düzeyinde doğrular.

### 3. İki gelen eşya alma yanıtı

İlk yanıt:

```text
26 01 04 58 c6 98 16 07 00 68 d1 01 00 c4 68 0a 00
```

- Opcode: `0x26`.
- Sonuç/status baytı: `01`.
- Slot: `04` = 4.
- Item ID: `58 c6 98 16` = `379111000`.
- Miktar: `07 00` = 7.
- Total gold: `68 d1 01 00` (little-endian uint32) = `119144`.
- Bundle ID: `c4 68 0a 00` = `682180`.
- Uzunluk: 17 bayt.

İkinci yanıt:

```text
26 01 ff 00 e9 a4 35 b3 02 1b d4 01 00 c4 68 0a 00
```

- Opcode: `0x26`.
- Sonuç/status baytı: `01`.
- Slot: `ff` = 255.
- Item ID: `00 e9 a4 35` = `900000000`.
- Miktar: `b3 02` = 691.
- Total gold: `1b d4 01 00` (little-endian uint32) = `119835`.
- Bundle ID: `c4 68 0a 00` = `682180`.
- Uzunluk: 17 bayt.

İki yanıt da önceki `item_get_result` log kayıtlarıyla alan alan eşleşir.

### 4. Önemli miktar farkı korundu

Bundle içerik yanıtında `379111000` için miktar `1`; item alma yanıtında aynı item ID için miktar `7` olarak gözlenmiştir. Ham paketler bu farkın parser kaynaklı olmadığını gösterir: `01 00` değeri içerik yanıtında, `07 00` değeri ayrı item alma yanıtındadır. Ancak neden 1'den 7'ye dönüştüğü veya bu alanların farklı semantik taşıyıp taşımadığı henüz bilinmiyor; yorum eklenmemiştir.

### 5. Güncellenmiş kesin bulgular

- Kutu `682180` için giden `0x24` isteği ve gelen `0x24` içerik yanıtı ham baytlarla doğrulandı.
- Gelen içerik yanıtında iki slotun item ID ve miktarları doğrudan çözüldü.
- Aynı kutu için iki giden `0x26` isteği, her birinin bundle ID ve item ID alanlarıyla doğrulandı.
- İki gelen `0x26` yanıtının status, slot, item ID, amount, total_gold ve bundle ID alanları parser kayıtlarıyla birebir eşleşti.
- `status=0x01` uygulamanın mevcut parser/UI mantığında alınmış eşya sonucu olarak ele alınıyor; bağımsız protokol spesifikasyonu veya sunucu kaynak kodu ile ayrıca doğrulanmış değildir.
- `slot=255` değerinin Gold için özel slot anlamı henüz bağımsız olarak kanıtlanmamıştır.
- `379111000` miktarının içerik yanıtında 1, alma yanıtında 7 olması gerçek iki ayrı ham yanıtta da mevcuttur; nedeni açık kalmıştır.

### 6. Sıradaki adım

Bir sonraki inceleme, bu ham paket alanlarını tekrar çözmek değil; kaynak kodda item ID `379111000` için miktar farkının nerede oluşabileceğini ve status/slot semantiğinin nasıl kullanıldığını hedefli incelemektir. Öncelik:
1. Oyun istemcisinin `0x24` bundle içerik yanıtını UI/envanter verisine nasıl aktardığını incelemek.
2. `0x26` item alma yanıtındaki amount alanının envanter güncellemesinde nasıl kullanıldığını izlemek.
3. `379111000` için içerik amount=1 ve sonuç amount=7 değerlerinin iki farklı alan/iş kuralı olup olmadığını belirlemek.
4. `status=1` ve `slot=255` anlamlarını istemci kaynak kodundaki dallanma ve kullanım yerlerinden doğrulamak.

Önceki aşamalarda kanıtlanan WASM→JS→WebSocket gönderim hattı yeniden incelenmeyecek. Bu aşamanın katkısı, loot/kutu protokolünün `0x24` ve `0x26` alanlarını ham paketlerden parser çıktısına kadar çapraz doğrulamaktır.

## On birinci aşama — Godot istemcisinde kutu miktarı, alma sonucu ve envanter güncellemesi

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Kullanıcının yerel Godot kaynak ağacından paylaştığı `scenes/ingame/ingame.gd` ve `ui/dropped_item_window.gd` kod kesitleri.
- Kapsam: Kutu 682180 için ham paketlerde görülen `379111000` miktar farkının istemci tarafındaki işlenişi. Bu bölüm sunucu tarafındaki farkın nedenini açıklamaz.

### 1. Opcode yönlendirmesi

`scenes/ingame/ingame.gd:9245–9250` gelen opcode'ları şu fonksiyonlara yönlendirir:

- `Op.WIZ_ITEM_DROP` → `_recv_item_bundle_drop(reader)`
- `Op.WIZ_BUNDLE_OPEN_REQ` → `_recv_bundle_open(reader)`
- `Op.WIZ_ITEM_GET` → `_recv_item_get(reader)`

### 2. Kutu içeriği yanıtının işlenmesi

`ingame.gd:20341–20366` içinde `_recv_bundle_open()`:

- Altı slotun her biri için `reader.u32()` ile `item_id`, `reader.i16()` ile `amount` okur.
- Bilinen eşya için `{"id": item_id, "count": amount, ...}` sözlüğünü oluşturur.
- Ardından bundle ID ve açılma sonucu alanlarını okur.
- Yanıt beklenen son kutuya aitse içeriği `_dropped_item_window.open()` fonksiyonuna verir.

`ui/dropped_item_window.gd:89–100` içindeki `open()`, gelen `contents` elemanlarını doğrudan `items` dizisine kopyalar. `_refresh()` ise `KoItemGrid.show_slot()` ve `KoItemGrid.fill_counts()` çağrılarıyla slot ve miktar etiketlerini bu diziden gösterir (`dropped_item_window.gd:191–199`).

Böylece kutu penceresindeki `379111000 × 1` değeri, `0x24` yanıtından okunan miktarın UI verisine aktarılmasıdır; bu aşamada miktarı 7'ye çeviren bir işlem görülmemiştir.

### 3. Eşya alma isteği

`dropped_item_window.gd:204–213` içindeki `request(index)`:

- Seçilen slottan yalnızca `item_id` değerini alır.
- `item_requested.emit(item_id)` sinyalini üretir.

`ingame.gd:20388–20395` içindeki `send_item_get(item_id)`, `0x26` paketine sırasıyla `bundle_id` ve `item_id` yazar; isteğe miktar alanı koymaz. Bu nedenle istemci isteği, kutu içeriğindeki `amount=1` değerini alma isteğinde ayrıca göndermemektedir.

### 4. Alma yanıtı ve result=1 dalı

`ingame.gd:20407–20421` içindeki `_recv_item_get()`:

- İlk baytı `result` olarak okur.
- `result` 1, 2 veya 5 ise slot ve item ID alanlarını okur.
- `result != 2` olduğunda `amount` alanını `i16` olarak okur.
- Ardından `total_gold` alanını okur ve bundle ID'yi okur.

`result=1` dalında (`ingame.gd:20442–20461`):

- Altın olmayan eşya için `window.answer_take(box, item_id, true)` çağrılır.
- Eşya görünür/tanınır ve slot indeksi geçerliyse `_add_dropped_to_inventory(slot_index, item_id, amount)` çağrılır.
- Altın için envanter miktarı bu `amount` alanından değil, `total_gold` değerinden güncellenir.

Bu, `result=1` değerinin **bu istemcinin uygulama mantığında** alınmış eşya dalına girdiğini kanıtlar. Sunucu protokolünün bağımsız bir spesifikasyonu olarak yorumlanmamalıdır.

### 5. Envanter miktarının atanması

`ingame.gd:20524–20538` içindeki `_add_dropped_to_inventory()`:

- Aynı item ID mevcut slotta bulunuyorsa `current["count"] = amount` atamasını yapar.
- Aksi halde yeni envanter girdisini `{"id": item_id, "count": amount, ...}` ile oluşturur.

Dolayısıyla `0x26` yanıtından okunan `amount=7`, istemci tarafından `1` üzerine eklenmez; envanter slotunun `count` alanına doğrudan atanır.

### 6. Kutu penceresinden kaldırma

`dropped_item_window.gd:146–155` içindeki `answer_take()`, aynı kutu ve item ID için `_requested[index]` işaretli slotu bulur. `taken=true` olduğunda `remove_at(index)` çağırarak pencere slotunu boşaltır. Bu fonksiyon miktar dönüştürmez veya envanter miktarı hesaplamaz.

### 7. 1 → 7 farkı için güncellenmiş sonuç

Bundle 682180 ham paketlerinde:

- `0x24` kutu içerik yanıtı: `379111000` için `amount=1`.
- `0x26` eşya alma yanıtı: aynı item ID için `amount=7`.

Godot istemci kaynak kodunda bu iki alan farklı amaçlarla kullanılır: `0x24` miktarı kutu penceresinin slot verisine aktarılır; `0x26` miktarı ise envanter `count` alanına atanır. İstek paketi yalnızca bundle ID ve item ID taşır. İncelenen istemci kodunda `1` değerini `7` yapan bir dönüşüm veya toplama işlemi bulunmamıştır.

**Kesin sonuç:** Miktar farkı iki ayrı gelen ham pakette zaten mevcuttur ve istemci bu değerleri ayrı akışlarda işler. **Henüz bilinmeyen:** Sunucunun kutu içerik yanıtında neden 1, alma yanıtında neden 7 gönderdiği; alanların oyun sunucusu tarafındaki kesin semantiği.

### 8. İnceleme durumu

- **Tamamlandı:** İstemcide `0x24` kutu içeriği → UI slot/miktar gösterimi akışı.
- **Tamamlandı:** UI tıklaması → `0x26` isteği (bundle ID + item ID) akışı.
- **Tamamlandı:** `0x26` `result=1` yanıtı → envanter miktarı ataması akışı.
- **Tamamlandı:** Kutu penceresindeki slotun başarılı alma yanıtından sonra kaldırılması.
- **Açık:** `amount=1` ile `amount=7` farkının sunucu tarafındaki nedeni ve `0x24` miktar alanının oyun mantığındaki kesin anlamı.
- Önceki WASM/WebSocket gönderim köprüsü bulguları bu incelemede yeniden ele alınmamıştır.


## On ikinci aşama — Kutu alma zamanlaması ve istemci kabul kuralları

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Kullanıcının paylaştığı `world/loot_box_rules.gd` (satır 23–118).
- Bu bölüm istemci tarafındaki kuralları kaydeder; sunucu protokolü veya sunucu miktar hesabı olarak yorumlanmamalıdır.

### 1. Mesafe kontrolü

- `PICKUP_RANGE = 20.0` (`:23`).
- `is_within_pickup_range(distance_squared)`, karesel mesafeyi `20²` ile karşılaştırır (`:53–54`).
- `client_may_open_at(dx, dz)`, `dx² + dz²` değerini bu kontrole verir (`:57–58`).
- Bu, istemcinin kutu açma akışında kullandığı 20 birimlik yerel mesafe sınırını kanıtlar; sunucunun ayrıca mesafe kontrolü yapıp yapmadığını göstermez.

### 2. Alma isteği için zamanlama

- `TAKE_AFTER_OPEN_SECONDS = 0.15` saniye (`:25`).
- `CLIENT_TAKE_WAIT_SECONDS = TAKE_AFTER_OPEN_SECONDS + 0.05` olduğundan toplam bekleme 0.20 saniyedir (`:27`).
- `client_may_take(answered, answer_arrived_at, now)`, yalnızca yanıt alınmışsa ve yanıt gelişinden itibaren en az 0.20 saniye geçmişse true döndürür (`:84–85`).
- Bu kural istemci tarafında alma isteğinin zamanlamasını sınırlar; sunucunun miktar/slot yanıtı üretimini açıklamaz.

### 3. Kutu yanıtı eşleştirmesi ve açılma sonuçları

- `is_answer_for_latest(answer_box, latest_asked)`, yalnızca `latest_asked != 0` ve iki kutu ID'si eşitse true döndürür (`:79–80`). Böylece istemci yalnızca en son sorduğu kutuya ait yanıtı kabul edecek şekilde eşleştirme yapar.
- Açılma sonuç sabitleri `OPEN_OPENED=0`, `OPEN_GONE=1`, `OPEN_NOT_YOURS=2`, `OPEN_TOO_FAR=3`, `OPEN_DEAD=4`, `OPEN_BUSY=5`, `OPEN_TOO_FAST=6`, `OPEN_CHANGING_ZONE=7` ve `OPEN_RESULT_COUNT=8` olarak tanımlıdır (`:34–42`).
- `open_result_text()` bu sonuçların bir kısmını istemci metin kimliklerine eşler (`:62–76`).

### 4. Miktar farkı açısından sonuç

Bu dosyada kutu slot miktarını `0x24` yanıtından alan, miktarı değiştiren veya `0x26` sonucundaki miktarı hesaplayan bir kural yoktur. Dosya yalnızca mesafe, yanıt eşleştirme ve alma zamanlamasını tanımlar. Önceki aşamada bulunan `0x24 amount=1` ve `0x26 amount=7` farkına bu dosya açıklama getirmez.

### 5. Kesinleşen ve açık kalan noktalar

- **Kesin:** İstemci tarafındaki alma bekleme eşiği 200 ms'dir.
- **Kesin:** Kutu yanıtı, en son istenen kutu ID'siyle eşleşmelidir.
- **Kesin:** İstemcinin yerel kutu açma mesafe sınırı 20 birimdir.
- **Açık:** `0x24` içeriğindeki miktar ile `0x26` alma yanıtındaki miktarın sunucu tarafındaki ilişkisi.
- **Açık:** `0x26` içindeki status ve slot değerlerinin protokol genelindeki anlamı; mevcut kaynak yalnızca istemcinin `result=1` dalındaki davranışını gösterir.


## On üçüncü aşama — Tracker miktar alanlarını dönüştürmüyor; AutoLoot sonuç miktarını durum kaydına taşımıyor

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Depodaki `tracker.py`, `LiveAnalyzer.process()`, `LiveAnalyzer._dispatch()` ve `AutoLootManager` kodu.
- Kapsam: Tracker'ın 0x24/0x26 miktarlarını nasıl çözdüğü ve otomasyon katmanının bu alanları nasıl kullandığı.

### 1. LiveAnalyzer ham miktarları ayrı ayrı okuyor

Gelen `0x24` dalında:
- Altı slotun her biri `struct.unpack_from("<Ih", payload, offset)` ile çözülür.
- İlk alan item ID (`uint32`), ikinci alan miktar (`int16`).
- `offset = 1 + index * 6` olduğundan her slot altı bayttır.
- Bundle ID payload offset 37'den, status offset 41'den okunur.

Gelen `0x26` dalında:
- Status `payload[1]` üzerinden okunur.
- Status 1/2/5 için item ID ve slot alanları çözülür.
- Status 2 dışında miktar `struct.unpack_from("<h", payload, 7)` ile okunur.
- Ardından total_gold ve bundle ID okunur.

Her iki dal da miktarı payload'dan doğrudan okur. Bu iki dal arasında `0x24` miktarını `0x26` miktarına çeviren, çarpan uygulayan veya miktarları toplayan bir kod yoktur.

### 2. Ham payload ayrıca hex olarak kaydediliyor

`_dispatch()`, opcode dallarına girmeden önce her çözümlenmiş payload için yön, opcode, uzunluk ve `payload.hex(" ")` değerini `decoded_packets` listesine ekler. Bu nedenle event alanları ile aynı paketin ham çözümlenmiş baytları karşılaştırılabilir. 682180 örneğinde paylaşılan 0x24 ve 0x26 ham payload'ları ile event miktarları eşleşmiştir.

### 3. AutoLootManager miktar sonucunu envanter benzeri bir kayda yazmıyor

`AutoLootManager._contents()`, 0x24 slot miktarını `items[slot]["amount"]` alanında saklar.

`_item_result()` ise gelen 0x26 sonucunu item ID, bundle ID, slot ve result üzerinden eşleştirir. Başarı kabul ettiği sonuçlarda ilgili slotu `items` sözlüğünden kaldırır; event içindeki `amount` değerini item kaydına veya ayrı bir alınan-eşya geçmişine kopyalamaz.

Bunun sonucu:
- Tracker'ın paket/event katmanında 0x26 miktarı mevcuttur.
- Ancak mevcut AutoLoot durum modeli, başarılı alma sonrası miktarı kalıcı bir sonuç alanı olarak saklamaz; slotu kaldırır.
- Bu, 1→7 farkının nedeni değildir. Yalnızca Tracker'ın otomasyon durumunda sunucu tarafından dönen miktarın sonradan görünürlüğünü kaybettiren bir tasarım sınırlamasıdır.

### 4. Sonuç ve açık soru

- **Kesin:** Tracker'ın parser'ı 0x24 ve 0x26 miktarlarını ayrı payload alanlarından doğrudan okur.
- **Kesin:** Parser içinde 1'i 7 yapan bir dönüşüm yoktur.
- **Kesin:** 0x26 amount değeri AutoLootManager'ın başarılı alma sonrası item durum kaydında saklanmaz.
- **Açık:** Sunucunun 0x24'teki miktar ile 0x26'daki miktara verdiği oyun mantığı anlamı ve neden farklı değerler gönderdiği.
- **Açık:** Bu örnekteki 7'nin sunucunun verdiği gerçek envanter miktarı mı, yoksa protokolde başka bir anlamı olan miktar alanı mı olduğu. İstemci kodu bu değeri envanter count alanına atar; bu tek başına sunucu semantiğini açıklamaz.

### 5. Takip için teknik sonuç

Miktar farkını araştırırken yeniden paket yakalamaya veya parser'ı değiştirmeye gerek yok. Mevcut kayıt zaten her iki ham payload'ı içeriyor. İleride Tracker tarafında iyileştirme yapılacaksa, başarılı `item_get_result` olaylarının `amount`, `slot`, `item_id`, `bundle_id` ve `result` alanları ayrı bir sonuç geçmişinde korunmalıdır. Bu, gözlemlenebilirliği artırır; oyun istemcisinin gönderim/oturum akışına müdahale gerektirmez.


## On dördüncü aşama — WASM callback 458 ve gerçek WebSocket gönderim argümanlarının kesinleşmiş kaydı

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Kullanıcının önceki konuşmalarda paylaştığı Chrome çalışma zamanı debugger gözlemleri. Bu bulgular yeni keşif değildir; daha önce elde edilmiş bulguların raporda tek yerde kalıcı olarak toplanmasıdır.
- Önemli çalışma kuralı: Bu bölümdeki veriler kullanıcıdan tekrar istenmeyecek; sonraki incelemelerde önce bu rapor kontrol edilecek ve doğrulanmış sonuçlar yeniden sorgulanmayacaktır.

### 1. Callback ve wrapper çağrısı

- WASM callback fonksiyonu: `$f6705`.
- Callback ID: `458`.
- Wrapper çağrısı: `obj.send(3, "BNmkAAAAAAAA")`.
- JavaScript metodu: `send`.
- WebSocket nesnesi: wrapper'ın `obj` alanındaki nesne.
- WASM wrapper parametrelerinde `p_argc=2`, `p_args=11309624`, `p_id=5`, `p_convert_callback=458` gözlenmiştir.

### 2. Gerçek Variant argüman türleri

| Argüman | Variant adresi | Tür kodu | Tür |
|---|---:|---:|---|
| 0 | `11309432` | `2` | INTEGER |
| 1 | `11309600` | `4` | STRING |

İkinci argüman OBJECT (24) değildir. Bu çağrı için `_js_id` üzerinden JavaScript nesne proxy çözümlemesi yapılması gerekmemektedir.

### 3. JavaScript argümanları ve socket

- İlk JavaScript argümanı: `3` (socket kimliği).
- İkinci JavaScript argümanı: `"BNmkAAAAAAAA"` (Base64 metni).
- Çağrı: `obj.send(3, "BNmkAAAAAAAA")`.

### 4. Base64 çözümleme ve gerçek WebSocket gönderimi

- `fromBase64(text)` ile Base64 metni çözülür.
- Çözülen veri uzunluğu: **9 bayt**.
- Çözülen baytlar: `04 D9 A4 00 00 00 00 00 00`.
- Sonraki gerçek gönderim: `entry.ws.send(...)`.

### 5. Kesinleşen zincir

`$f6705` (callback 458) → iki Variant argümanının JavaScript'e çevrilmesi → `obj.send(3, "BNmkAAAAAAAA")` → `fromBase64(text)` → `04 D9 A4 00 00 00 00 00 00` (9 bayt) → `entry.ws.send(...)`.

### 6. Kanıt sınırı

Bu gözlem, söz konusu WebSocket gönderim örneğinin callback, argüman türleri, socket kimliği, Base64 çözümlemesi ve gerçek WebSocket gönderimine kadar olan bölümünü kesinleştirir. Bu 9 baytlık örneğin loot/kutu komutu olduğu veya belirli bir oyun opcode'una karşılık geldiği bu bulgularla tek başına kanıtlanmış değildir. Ayrıca bu kayıt, 9 baytın WASM belleğinde ilk oluşturulduğu adresi ya da olası oyun-paketi dönüşümünün nerede yapıldığını henüz belirlemez.

### 7. Sonraki konuşmalar için tekrar etmeme kuralı

Bu raporda yukarıda kayıtlı olan callback ID 458, `$f6705`, Variant adresleri/türleri, `obj.send(3, "BNmkAAAAAAAA")`, socket kimliği 3, Base64 çözümleme, 9 baytlık hex veri ve `entry.ws.send(...)` bilgileri kullanıcıdan tekrar istenmeyecektir. Yeni inceleme, yalnızca henüz açık kalan veri kaynağı/dönüşüm noktası veya loot metoduna çalışma zamanı erişim bağlantısı gibi çözülmemiş sorulara odaklanacaktır.



## On beşinci aşama — Tarayıcıda Engine örneği ve KO_HUB yakalama

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Kullanıcının canlı Myko Retro sayfasında Chrome konsolundan aldığı çalışma zamanı çıktıları.
- Amaç: İstemcinin kendi oyun metotlarına ve oturum nesnelerine erişim sağlayabilecek JavaScript nesne yolunu belirlemek. Bu aşamada oyun komutu veya ağ gönderimi çağrılmadı.

### 1. Engine örneğinin yakalanması

- Sayfa bootstrap kodu, window.Engine sınıfını okuyup global özelliği siliyor ve ardından new Engine(ENGINE_CONFIG) ile gerçek örneği oluşturuyor.
- document-start aşamasında kurulan geçici Tampermonkey yakalayıcısı, window.Engine atamasını Proxy ile sararak constructor çağrısındaki örneği window.__KO_ENGINE_INSTANCE__ alanında tuttu.
- ko-hub olayını dinleyen aynı geçici yakalayıcı, olayın detail nesnesini window.__KO_HUB__ alanında tuttu.
- Kullanıcının son doğrulama çıktısı: engineCaptured=true, runtimeReady=true, hubCaptured=true.
- Dolayısıyla gerçek Engine örneği, başlatılmış rtenv runtime nesnesi ve KO hub nesnesi çalışma zamanında erişilebilir durumda.

### 2. Runtime arayüzünün sınırlı kontrolü

| Özellik | Sonuç |
|---|---|
| typeof rtenv.HEAPU8 | object |
| typeof rtenv.HEAPU32 | object |
| typeof rtenv.ccall | undefined |
| typeof rtenv.cwrap | function |
| typeof rtenv.getValue | undefined |
| typeof rtenv.setValue | undefined |
| typeof rtenv.UTF8ToString | undefined |
| typeof rtenv.stringToUTF8 | undefined |

Bu sonuçlar Emscripten runtime belleğinin ve cwrap arayüzünün erişilebilir olduğunu gösterir. GDScript metotlarına, SceneTree'ye veya oyun nesnelerine doğrudan erişim sağlandığını kanıtlamaz.

### 3. KO_HUB ve önceki capture nesnesi

| Alan | Sonuç |
|---|---|
| typeof KO_HUB.session | object |
| typeof KO_HUB.send | undefined |
| typeof window.__KO_CAPTURED__.session | undefined |
| typeof window.__KO_CAPTURED__.socket | undefined |

session nesnesi KO_HUB üzerinde mevcut. Önceki __KO_CAPTURED__ nesnesinde aynı isimli alan yok; bunlar eşdeğer varsayılmayacak. KO_HUB.send bulunmadı; bu nesne doğrudan oyun paketi gönderme API'si olarak sınıflandırılamaz.

### 4. Güvenli inceleme sınırı

- Reflect.ownKeys(rtenv) ile runtime'ın tüm özelliklerini topluca enumerate etmeye çalışan geniş sorgu RangeError: Too many properties to enumerate hatası verdi.
- Bu sorgu sonrasında tarayıcı/oyun geçici olarak yanıtsız kaldı.
- Sonraki sınırlı tür sorgusu başarıyla yanıt verdi.
- Tekrar etmeme kuralı: Büyük rtenv / Emscripten Module nesnesinde Reflect.ownKeys, derin recursive enumeration veya tüm bellek/runtime taraması yapılmayacak. İnceleme yalnızca küçük ve belirli nesne/alanlarla, sınırlı Object.keys kullanılarak yürütülecek.

### 5. Sonraki hedef

### 5.3. KO_HUB.packs ve KO_HUB.shell incelemesi

- Kullanıcı, `Object.getOwnPropertyDescriptor` kullanan sınırlı incelemenin JSON çıktısını paylaştı.
- `KO_HUB.packs` üyeleri: `state`, `retry`, `load`, `lazy`, `take`, `release`, `sha`.
- Fonksiyon kaynaklarından görülen davranış:
  - `state(wanted)`: `stageSummary(packs, wanted, failed)` sonucunu JSON olarak döndürür.
  - `retry()`: `failed` doğruysa `run()` çağırır.
  - `load(file, keep)`: `jobs` ve `downloader` üzerinden dosya indirme işi kurar.
  - `lazy(file)`: dosyanın indirme işi durumunu döndürür.
  - `take(file)`: indirme işi `chunk` aşamasındaysa byte parçasını alır ve işi `wait` aşamasına geçirir.
  - `release(file, mounted)`: indirme işini `jobs` içinden kaldırır, iptal eder ve varsa bekleyen callback'i tamamlar.
  - `sha(file)`: `downloader.sha(file)` çağrısını döndürür.
- `KO_HUB.shell` yalnızca `api` alanını içeriyor; türü `number`. Bu alan çağrılabilir fonksiyon veya oyun nesnesi referansı değildir.
- **Kanıta dayalı sonuç:** `KO_HUB.packs`, asset/paket dosyası indirme ve chunk yaşam döngüsü yöneticisidir; oyun içi `send_bundle_open`, `send_item_get`, SceneTree veya GDScript node erişimi olduğuna dair kanıt yoktur. `KO_HUB.shell.api` de bu amaçla kullanılamaz.
- Önceki sınıflandırmayla birlikte `KO_HUB.session` ve `KO_HUB.packs` oyun komut API'si adayı olmaktan çıkarılmıştır. `KO_HUB.socket` daha önce gözlenen Base64 → WebSocket taşıma yoludur; oyun paketi üretim API'si olarak kullanılmayacaktır.
- Bu incelemede hiçbir `packs` fonksiyonu çağrılmadı; indirme, oyun komutu veya ağ gönderimi tetiklenmedi.
- **Sonraki hedef:** Yakalanmış Engine örneğinin yalnızca iki kendi özelliğinin adını ve descriptor türünü okumak; böylece erişilebilir runtime/config referanslarını ayırmak. Büyük runtime nesnesinde toplu enumeration yapılmayacak.

### 5.2. KO_HUB ve session üyelerinin gerçek adları / işlev sınırı

- Kullanıcı, sınırlı JSON.stringify sorgusunun tam çıktısını paylaştı.
- `KO_HUB` üyeleri (14): `screen`, `glQueries`, `shaderProbe`, `frameProbe`, `memoryProbe`, `session`, `initialMemory`, `wasmCodeCache`, `shell`, `packs`, `socket`, `leave`, `paste`, `file`.
- `KO_HUB.session` üyeleri (6): `stage`, `build`, `memory`, `reports`, `error`, `drop`.
- Fonksiyon kaynakları:
  - `stage(name)`: `SESSION_STAGES` içinde bulunan aşama adını `record.s` alanına yazar ve `save()` çağırır.
  - `build(sha)`: 64 karakterlik hex SHA biçimini doğrular; ilk 8 karakterini `record.v` alanına yazar ve `save()` çağırır.
  - `memory(state)`: `initialMemory = state` ataması yapar.
  - `drop(query)`: `DROP_QUERY_PATTERN` ile eşleşen string için `sendDiagBeacon(win, doc, DROP_BEACON_PATH, query)` çağırır.
  - `reports` bir Promise; `error` nesne türünde fakat constructor bilgisi null.
- **Kanıta dayalı sınıflandırma:** Bu üyeler oturum aşaması/build/memory tanılama kaydı ve tanılama beacon'ı davranışları gösterir. Oyun oturumu, SceneTree, GDScript node'u veya oyun komut API'si olduklarına dair kanıt yoktur. `KO_HUB.session`, oyun metotlarına erişim yolu adayı olmaktan çıkarılmıştır.
- `KO_HUB` üzerindeki `packs`, `shell`, `socket`, `leave` gibi diğer üyeler henüz oyun API'si olarak sınıflandırılmamıştır; yalnızca adlarından işlev çıkarımı yapılmayacaktır.
- Bu incelemede hiçbir session fonksiyonu çağrılmadı; oyun komutu veya ağ gönderimi yapılmadı.
- Sonraki hedef: yalnızca `KO_HUB.packs` ve `KO_HUB.shell` nesnelerinin sınırlı, getter çalıştırmayan özellik tanımlarını incelemek. `socket` nesnesi transport/diagnostic katmanı olarak ayrıştırılmadan oyun paketi API'si sayılmayacaktır.

### 5.1. Sınırlı hub/session enumerasyonu sonucu

- Kullanıcı, yukarıdaki sınırlı `describe()` sorgusunu çalıştırdı.
- Konsol çıktısı `hub: Array(14)` ve `session: Array(6)` olarak geldi. Bu, `Object.keys(KO_HUB)` için 14, `Object.keys(KO_HUB.session)` için 6 özelliğin bulunduğunu gösterir.
- Chrome konsolu dizilerin elemanlarını kapalı gösterdiği için özellik adları, türleri ve fonksiyon kaynakları henüz okunmuş değildir. Dolayısıyla bu aşamada session metotlarının adları veya görevleri hakkında çıkarım yapılmayacaktır.
- Sonraki adım yalnızca bu iki küçük diziyi `JSON.stringify(..., null, 2)` ile metin olarak açmaktır; `rtenv` taraması yapılmayacaktır.

Bir sonraki hedef KO_HUB.session nesnesinin sınırlı yüzeyini çıkarmaktır. Bunun için hazırlanan son sorgu henüz kullanıcı tarafından çalıştırılıp sonucu paylaşılmadı. Çıktı gelmeden session altındaki metotların adları veya işlevleri hakkında sonuç çıkarılmayacak.

~~~javascript
(() => {
    const k = window.__KO_HUB__;

    function describe(obj) {
        if (!obj) return null;
        try {
            return Object.keys(obj).slice(0, 40).map(key => {
                let v;
                try { v = obj[key]; }
                catch { return { key, error: "read failed" }; }

                return {
                    key,
                    type: typeof v,
                    constructor: v?.constructor?.name ?? null,
                    function: typeof v === "function"
                        ? Function.prototype.toString.call(v).slice(0, 180)
                        : undefined
                };
            });
        } catch (e) {
            return { error: String(e) };
        }
    }

    return { hub: describe(k), session: describe(k?.session) };
})();
~~~

### 6. Mevcut sonuç ve kanıt sınırı

- Kesin: Sayfa bootstrap'ının oluşturduğu gerçek Engine instance yakalandı.
- Kesin: Engine'in başlatılmış rtenv nesnesi erişilebilir; HEAPU8, HEAPU32 ve cwrap mevcuttur.
- Kesin: KO_HUB yakalandı ve KO_HUB.session bir nesnedir.
- Kesin: KO_HUB.send mevcut değildir.
- Henüz kanıtlanmadı: SceneTree / root node / ingame node / GDScript nesnelerine erişim yolu.
- Henüz kanıtlanmadı: KO_HUB.session nesnesinin oyun metotlarına erişim sağlayıp sağlamadığı.
- Henüz kanıtlanmadı: Mevcut oyun API'si üzerinden bir oyun eyleminin istemcinin kendi paket üretim ve gönderim zincirine aktarılması.
- Bu aşamada istemci kaynak dosyaları değiştirilmedi; KO_Tracker entegrasyonu yapılmadı; ham WebSocket veya doğrudan paket gönderimi denenmedi.


## On beşinci aşama ek kaydı — KO_HUB.packs/shell ve Engine instance yüzeyi

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Kullanıcının canlı sayfada çalıştırdığı iki sınırlı Object.getOwnPropertyDescriptor sorgusunun çıktısı.
- KO_HUB.packs için yedi özellik gözlendi: state, retry, load, lazy, take, release, sha.
- Kaynak parçaları, packs nesnesinin asset indirme işlerini ve indirme chunk'larının yaşam döngüsünü yönettiğini gösteriyor. Bu nesnede oyun komutu, GDScript node veya oyun oturumu API'si olduğuna dair bulgu yok.
- KO_HUB.shell nesnesinin tek özelliği api; türü number. Çağrılabilir bir API fonksiyonu veya oyun nesnesi referansı değil.
- Yakalanan Engine instance'ının sınırlı Object.keys(e) çıktısında yalnızca iki kendi özelliği bulundu: config (Object) ve rtenv (Object). Descriptor kontrollerinde ikisi de doğrudan data property olarak okundu; getter çalıştırılmadı.
- Bu sonuç, Engine instance'ın erişilebilir yüzeyinde ayrı bir SceneTree/ingame/node alanı görünmediğini gösterir. Ancak GDScript nesnelerinin runtime içindeki başka erişim yollarını dışlamaz.
- Önceki bulgularla birlikte: KO_HUB.session tanılama/telemetri, KO_HUB.packs asset indirme, KO_HUB.shell.api sayısal alan, KO_HUB.socket ise taşıma katmanı olarak ayrıştırılmıştır. Bunlar oyun metotlarına doğrudan çağrı yolu olarak kullanılmayacak.
- Bu sorgularda hiçbir fonksiyon çağrılmadı; oyun eylemi, paket gönderimi veya ağ isteği tetiklenmedi.

### Sonraki hedef — Engine.config ve sınırlı runtime arayüzü

- İlk olarak yalnızca e.config üzerindeki sınırlı kendi özellikler ve getModuleConfig fonksiyonunun descriptor/kaynak bilgisi incelenecek. Özellikle bu fonksiyonun runtime modülüne ko dışında hangi referansları eklediği veya sakladığı varsayılmayacak.
- İkinci olarak e.rtenv üzerinde yalnızca önceden bilinen ve dar kapsamlı runtime yüzeyi (ör. cwrap, HEAPU8, HEAPU32 ve küçük bir Object.keys örneklemi) kontrol edilecek. Büyük runtime nesnesinde Reflect.ownKeys, recursive enumeration veya toplu bellek taraması yapılmayacak.
- Amaç, WASM export/runtime arayüzünden Godot nesne yaşam alanına giden somut bir erişim noktası bulunup bulunmadığını belirlemek. Bu aşamada henüz GDScript node erişimi veya oyun metodu çağrısı kanıtlanmış değildir.


## On beşinci aşama ek kaydı — Engine.config ve Emscripten runtime arayüzü

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Kullanıcının canlı sayfada çalıştırdığı sınırlı descriptor ve Object.keys sorgusunun JSON çıktısı.
- Engine.config kendi özellikleri arasında unloadAfterInit, onPrintError, onPrint, onProgress, canvas, executable, mainPack, locale, canvasResizePolicy, persistentPaths, persistentDrops, experimentalVK, focusCanvas, serviceWorker, gdextensionLibs, fileSizes, emscriptenPoolSize, godotPoolSize, args, onExecute, onExit ve getModuleConfig alanlarını içeriyor.
- config.getModuleConfig bir fonksiyon. Görünen kaynak başlangıcı, temel config üretildikten sonra instantiateWasm yolunu kontrol eden ve gerektiğinde WebAssembly.instantiateStreaming/fetch kullanan bir katman olduğunu gösteriyor. Bu fonksiyonun oyun nesnesi veya GDScript node referansı döndürdüğüne dair kanıt yok.
- rtenv üzerinde gözlenen anahtarlar: print, printErr, thisProgram, noExitRuntime, dynamicLibraries, emscriptenPoolSize, instantiateWasm, locateFile, mainScriptUrlOrBlob, ko, wasmMemory, requestAnimationFrame, pauseMainLoop, resumeMainLoop, request_quit, onExit, initConfig, initFS, copyToFS, HEAP8/16/32 ve unsigned varyantları, HEAPF32/F64, HEAP64/HEAPU64, callMain, cwrap, _free, __Z14godot_web_mainiPPc, _main, _malloc, __emwebxr_on_input_event, __emwebxr_on_simple_event, __emscripten_thread_crashed, calledRun ve ctx.
- Kesin: cwrap fonksiyonu, _malloc, _free, _main, __Z14godot_web_mainiPPc, wasmMemory ve ko alanları runtime üzerinde mevcut.
- Yorum sınırı: Bu semboller Emscripten/Godot WASM çalışma zamanı ve giriş/yardımcı işlevleriyle uyumludur. Tek başlarına GDScript metodlarını çağırma veya SceneTree/Node erişimi sağlamazlar.
- Bu sorguda hiçbir runtime fonksiyonu çağrılmadı; oyun eylemi veya ağ gönderimi tetiklenmedi.
- Sonraki inceleme: Yalnızca seçilmiş runtime fonksiyonlarının descriptor ve kaynak imzasını, cwrap'ın kendi kaynak başlangıcını ve runtime anahtar sayısını kontrol etmek. cwrap ile bilinmeyen fonksiyon adı çağrısı, _main çağrısı veya bellek taraması yapılmayacak. Hedef, export arayüzünün sınırını belirlemek; ardından varsa Godot'un web köprüsü/import-export katmanına yönelmek.


## On beşinci aşama ek kaydı — cwrap ve WASM export fonksiyonlarının sınırı

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Kullanıcının canlı sayfada rtenv üzerinde çalıştırdığı sınırlı descriptor/source sorgusu.
- Runtime üzerinde 40 enumerable own key bulundu. Seçilen alanlardan cwrap, _malloc, _free, _main, __Z14godot_web_mainiPPc, callMain ve request_quit fonksiyon türünde.
- cwrap kaynak başlangıcı: numeric argümanlar ve numeric return için doğrudan getCFunc(ident) döndürür; diğer tip kombinasyonlarında argümanları ccall(ident, returnType, argTypes, args, opts) yoluna verir. Bu, C/WASM export isimlerini JS tarafından çağırmak için Emscripten sarmalayıcısıdır; tek başına Godot SceneTree veya GDScript metotlarını adlarıyla çağırma API'si değildir.
- _malloc, _free, _main ve __Z14godot_web_mainiPPc native WASM fonksiyonları olarak gözlendi (Function.prototype.toString çıktısı native code). Bu fonksiyonların varlığı yalnızca ilgili native export/entry point'lerin runtime'a bağlandığını gösterir; GDScript oyun metotlarına doğrudan çağrı yolu kanıtlamaz.
- callMain kaynak başlangıcı _main girişini çağırıp argv hazırlar. Bu bir program başlatma yoludur; oyun eylemi çağrısı değildir.
- request_quit kaynak başlangıcı GodotOS.request_quit() çağırır; bu bir kapatma/çıkış API'sidir.
- ctx alanı WebGL2RenderingContext nesnesidir; oyun node/metot referansı değildir.
- **Sonuç:** Mevcut rtenv yüzeyinde görünen çağrılabilir işlevler Emscripten bellek/program girişleri ve kapatma işlevleriyle sınırlı. cwrap üzerinden rastgele sembol çağırmak veya _main/callMain'i tekrar çalıştırmak doğru test değildir; oyun durumunu bozabilir. GDScript metoduna erişim henüz bulunmadı.
- Bu incelemede hiçbir fonksiyon çağrılmadı; oyun eylemi, paket gönderimi veya ağ gönderimi tetiklenmedi.
- Sonraki araştırma yönü: Emscripten runtime'ın JS import/export sınırında Godot'un JavaScriptBridge veya web platform katmanına ait, oyun nesnesi/Variant/Callable erişimini sağlayan açık bir köprü olup olmadığını kaynak/WAT kanıtıyla incelemek. Var olmayan veya doğrulanmamış C export isimlerini cwrap ile denemeyeceğiz.


## On altıncı aşama — JavaScriptBridge yönü ve Godot nesne kayıt altyapısı

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynakları: `autoload/platform.gd` kaynak dökümü (özellikle 18-22, 1662-1695); canlı `Engine.rtenv` sorgusu; WASM içindeki Godot metin/veri bölümü dökümü.
- `Platform._js(code)`, Godot tarafından `JavaScriptBridge.eval(code)` çağırır. `JavaScriptBridge.get_interface(name)` de tarayıcıdaki `window` arayüzlerini Godot tarafına taşımak için kullanılır.
- `Platform._web_hidden_interface(member)` akışı, `Module.ko.<member>` JS nesnesini rastgele isimli geçici `window` alanına koyar, `JavaScriptBridge.get_interface(slot)` ile Godot tarafında JavaScriptObject olarak alır ve geçici alanı siler. Bu, JS nesnesinin Godot'a aktarılmasıdır; ters yönde çalışan bir Godot Node/SceneTree nesnesini JS'e veren API değildir.
- `Platform.socket_send()` bu mekanizmayı yalnızca `Module.ko.socket` nesnesini alıp `.send(handle, base64)` çağırmak için kullanır. Dolayısıyla mevcut socket hook'u oyun metodu/oyun nesnesi hook'u değildir.
- WASM veri bölümünde Godot motoruna ait `JavaScriptBridge`, `SceneTree`, `get_main_loop`, `get_tree`, `ObjectDB` ve çok sayıda `MethodBind` metin/metadata izi mevcut. Bu, motorun nesne sistemi ve metod bağlama altyapısının binary içinde bulunduğunu doğrular; ancak salt string varlığı bu metotların JS/WASM export olarak çağrılabildiğini veya çalışan oyun nesnesinin adresini vermez.
- **Güncel teknik sonuç:** Önceki aday olan `_godot_js_wrapper_object_call` JS nesneleri üzerinde metot çağıran Godot→JS köprüsüdür. Onu JS'den Godot Node çağırma noktası olarak kullanmak yön hatası olur. `JavaScriptBridge` ve `Module.ko` da mevcut kanıta göre ters yönlü erişim sağlamıyor.
- Bu nedenle gerçek hook arayışı artık Godot C++ nesne altyapısına daraltıldı: `ObjectDB` instance lookup + `Engine.get_main_loop()` / `SceneTree` + `ClassDB/MethodBind` çağrı mekanizmasının WASM tarafındaki fonksiyon/adres ilişkisi. Şu anda bu zincirin çalışan instance adresi ve çağrılabilir fonksiyon adresi henüz çözülmüş değil; bunları varmış gibi raporlamıyoruz.
- Hiçbir WASM fonksiyonu, MethodBind veya oyun metodu çağrılmadı; oyun durumuna ya da ağ trafiğine müdahale edilmedi.


## On yedinci aşama — WAT deposu üzerinden JavaScriptBridge MethodBind metadata doğrulaması

- İnceleme tarihi: 2026-12-08.
- Kaynak doğrudan kullanıcının verdiği GitHub deposundaki `index_wat_part_022.wat`; yerel `C:\Users\LENOVO\Desktop\index.wat` dosyasına ihtiyaç duyulmadı.
- `index_wat_part_022.wat` içinde `JavaScriptBridge` sınıf kaydı bulundu. Kayıt çevresinde şu MethodBind imza metadata'ları yer alıyor: dönüş tipi `Variant` + `String` + `bool`; `JavaScriptObject` dönüşü + `String`; `JavaScriptObject` dönüşü + `Callable`; `bool` dönüşü + `JavaScriptObject`; `Vector<uint8_t>` dönüşü + `JavaScriptObject`; ayrıca vararg `JavaScriptBridge::Variant` MethodBind.
- Aynı bölümde `JavaScriptObjectImpl` ve `JavaScriptObject` sınıf metadata'sı da mevcut.
- Bu, Godot 4.5 binary'sinde JavaScriptBridge ve JavaScriptObject native sınıf/method bağlarının gerçekten kayıtlı olduğunu gösterir. Ancak WAT data bölümündeki bu metadata tek başına MethodBind'in çalışan adresini, method name → bind eşlemesini veya JS tarafından doğrudan çağrılabilir bir export'u göstermez.
- `ObjectDB::get_instance(ObjectID(...))` metni de WAT data bölümünde hata/koşul mesajı içinde bulundu. Bu bir fonksiyon gövdesi veya export kanıtı değildir.
- `get_main_loop`, `get_tree`, `object_get_instance_from_id` gibi adlar da string havuzunda geçiyor; bu aşamada bunların ilgili fonksiyonların WASM export adı/adresi olduğu doğrulanmadı.
- **Sonuç:** JavaScriptBridge sınıfı mevcut, fakat bu köprü Godot → JavaScript yönünde. WAT parça 022'deki MethodBind metadata'sı JavaScript → Godot çalışan Node/SceneTree erişim hook'u sağlamıyor. Gerçek oyun nesnesi hook'u için fonksiyon gövdeleri ve MethodBind kayıtlarının isim/adres eşlemesi araştırılmalı.

## On sekizinci aşama — Engine instance, Emscripten runtime ve KO_HUB yüzeyinin canlı doğrulaması

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynağı: Kullanıcının canlı Myko Retro sayfasında çalıştırdığı sınırlı, getter çalıştırmayan descriptor incelemeleri ve fonksiyon kaynak çıktıları.
- Bu kayıt, önceki aşamalardaki Engine/runtime/KO_HUB bulgularını tekrar etmek yerine yeni incelenen yüzeyin sonuçlarını ekler.

### 1. Engine instance ve prototype

- `window.__KO_ENGINE_INSTANCE__` mevcut; kendi özellikleri `config` ve `rtenv`.
- Engine prototype üzerinde `init`, `preloadFile`, `start`, `startGame`, `copyToFS`, `requestQuit`, `installServiceWorker`, `load` ve `unload` metotları gözlendi.
- Bu metotların görünen kaynakları başlatma, dosya ön yükleme, runtime başlatma, dosya sistemine kopyalama ve çıkış işlemlerine aittir. Prototype üzerinde SceneTree, Node veya çalışan oyun karakteri referansı gözlenmedi.
- Bu sonuç, Engine örneğinin görünen JS yüzeyinde oyun nesnesi erişim API'si bulunduğunu göstermiyor; runtime içindeki diğer yolları tek başına dışlamaz.

### 2. Emscripten runtime yüzeyi

- `rtenv` üzerinde 40 own key gözlendi. İlgili alanlar arasında `instantiateWasm`, `ko`, `wasmMemory`, `HEAP8/16/32`, `HEAPU8/16/32`, `HEAPF32/F64`, `HEAP64/HEAPU64`, `callMain`, `cwrap`, `_malloc`, `_free`, `_main` ve `__Z14godot_web_mainiPPc` bulunuyor.
- `cwrap` kaynak başlangıcı, numeric argüman/return kombinasyonlarında `getCFunc(ident)`, diğer kombinasyonlarda `ccall(...)` yolunu kullanıyor. Bu Emscripten export çağırma sarmalayıcısıdır; GDScript metodu veya Node çağırma API'si olduğu kanıtlanmadı.
- `callMain`, `_main` girişini argv hazırlayarak çağırıyor; oyun metodu çağırma yolu değildir.
- `request_quit` kaynak kodu `GodotOS.request_quit()` çağırıyor. `ctx` ise `WebGL2RenderingContext`; oyun nesnesi değildir.
- Hiçbir export, `cwrap`, `_main` veya `callMain` fonksiyonu çağrılmadı.

### 3. KO_HUB üyelerinin işlev sınırı

- `KO_HUB` ve `rtenv.ko` aynı 14 üyeli yardımcı yüzeyi gösteriyor: `screen`, `glQueries`, `shaderProbe`, `frameProbe`, `memoryProbe`, `session`, `initialMemory`, `wasmCodeCache`, `shell`, `packs`, `socket`, `leave`, `paste`, `file`.
- `shell.api` sayısal değer `2`.
- `memoryProbe`: `installed`, `error`, `take`. `take()` kaynak kodu bellek/UA ölçüm sayaçlarını topluyor ve sıfırlıyor.
- `frameProbe`: `on`, `installed`, `error`, `setOn`, `run`, `take`, `takeGpu`. Kaynak kodu kare döngüsü süresi, gecikme, worker sayacı ve GPU timer ölçümlerini topluyor.
- `shaderProbe`: `on`, `installed`, `error`, `calls`, `ms`, `take`. İzlenen WebGL işlemleri `compileShader`, `getShaderParameter`, `linkProgram`, `getProgramParameter`.
- `glQueries`: `on`, `installed`, `error`, `answered`, `passed`; `passed` altında `getParameter` ve `isEnabled` alanları bulunuyor.
- `screen`: `ownsCanvas`, `frame`, `keyboardCover`; ekran/canvas boyutlandırma ve görünüm yardımcıları.
- Bu kaynaklar ölçüm, tanılama, ekran ve WebGL yardımcı işlevleridir. Hiçbiri çalışan Godot Node, SceneTree veya karakter nesnesine referans verdiğini göstermiyor.
- Bu aşamadaki sorgular yalnızca descriptor/alan/kaynak okuması yaptı; `take`, `setOn`, `run` veya diğer hub fonksiyonları çağrılmadı.

### 4. Socket yüzeyinin teyidi

- `ko.socket` alanları: `open`, `state`, `closeCode`, `closeInfo`, `drain`, `farewell`, `send`, `takeBuffered`, `close`.
- `send(id, text)` kaynağı, Base64 metnini `fromBase64(text)` ile byte dizisine çevirip hazır WebSocket'e `entry.ws.send(...)` olarak iletir.
- `open(url)` WebSocket oluşturur; gelen ArrayBuffer mesajlarını `Uint8Array` olarak kuyruğa alır. `drain(id)` kuyruktaki gelen verileri uzunluk önekli birleştirilmiş byte dizisi olarak Base64'e dönüştürür.
- Bu, tarayıcı WebSocket taşıma adaptörüdür. Oyun paketi/Variant üreticisi veya Godot oyun metodu çağrı API'si olduğuna dair kanıt değildir. Mevcut araştırma hedefi açısından doğrudan oyun nesnesi hook'u olarak sınıflandırılmayacaktır.

### 5. Güncel sonuç ve araştırma yönü

- Kesin: Gerçek Engine instance, Emscripten runtime ve KO yardımcı hub nesnesi canlı sayfada erişilebilir.
- Kesin: İncelenen Engine prototype ve KO_HUB yüzeyinde çalışan karaktere/SceneTree'ye doğrudan erişim sağlayan bir alan veya metot görülmedi.
- Kesin: `memoryProbe`, `frameProbe`, `shaderProbe`, `glQueries` performans/WebGL tanılama bileşenleridir.
- Kesin: `ko.socket.send` Base64 → byte → WebSocket taşıma yoludur; oyun paketi üretim noktası değildir.
- Henüz kanıtlanmadı: JS tarafından çağrılabilir Godot ObjectDB instance lookup, çalışan SceneTree/root Node referansı veya GDScript metodu çağırma yolu.
- Sonraki hedef, geniş nesne enumerasyonu veya bellek taraması yapmak değil; WAT'ta daha önce belirlenen Godot web wrapper/import sınırından geriye doğru, JavaScript tarafına Godot Object/Variant/Callable döndüren somut bir ters yönlü API olup olmadığını fonksiyon gövdesi ve çağrı ilişkisiyle doğrulamaktır. Yalnızca string/metadata eşleşmesi erişim kanıtı sayılmayacaktır.
- Bu incelemede hiçbir oyun fonksiyonu çağrılmadı; karakter hareketi, oyun komutu, paket gönderimi veya ağ trafiği tetiklenmedi.

## On dokuzuncu aşama — Canlı KO socket hook'u ve transport çerçevesi bulgularının rapora eklenmesi

- İnceleme tarihi: 2026-12-08.
- Kanıt kaynakları:
  1. Kullanıcının canlı tarayıcı konsolunda çalıştırdığı window.__KO_ENGINE_INSTANCE__?.rtenv?.ko?.socket sorgusu ve socket.send hook çıktısı.
  2. Kullanıcının bu konuşmada paylaştığı önceki 111.txt analiz özeti. Bu özetin ham dosyası bu aşamada bağımsız olarak yeniden okunamadığından 62 kayıtlık istatistikler, ham dosyadan yeniden doğrulanmış veri değil, önceki analizden aktarılan bulgu olarak işaretlenmiştir.
  3. Önceki kaynak incelemesinde kaydedilen autoload/net.gd, autoload/platform.gd ve Module.ko.socket.send davranışları.

### 1. Canlı JS socket nesnesine erişim — doğrulandı

- window.__KO_ENGINE_INSTANCE__ üzerinden rtenv.ko.socket nesnesine erişildi.
- Kullanıcı tarafından kurulan socket.send hook'u gerçek gönderim sırasında çalıştı ve [KOT SOCKET SEND] kaydı üretti.
- Paylaşılan örnek kayıtta zaman 2026-12-08T11:35:34.696Z, socket ID 3, argüman türü string, Base64 metin uzunluğu 12, Base64 çözümünden sonraki byte uzunluğu 9 olarak raporlandı.
- Orijinal çağrı argümanları [3, "BHK2AwAAAAAA"] idi.
- **Kesin sonuç:** KO_Tracker userscript'i, çalışan Godot web runtime'ının ko.socket.send(id, text) JavaScript adaptörüne erişebilir ve gerçek istemci gönderimini gözlemleyebilir. Socket ID 3 bu gözlem örneğinde kullanılmıştır; her oturumda sabit kalacağı varsayılmayacaktır.

### 2. Socket adaptörünün gerçek görevi — transport katmanı

- Kaynakta görülen ko.socket.send(id, text), Base64 metnini byte dizisine çevirip hazır WebSocket'in send() metoduna iletir.
- Bu katman, uygulama verisini WebSocket'e taşıyan adaptördür. Godot StreamPeer / Net.send(writer) / _conn.send_payload(writer.data) çağrılarının eşdeğeri değildir.
- autoload/net.gd içindeki üst seviye yol send(writer) → _conn.send_payload(writer.data); autoload/platform.gd içindeki platform yolu ise Platform.socket_send(handle, bytes) → Module.ko.socket.send(handle, base64) şeklindedir.
- Dolayısıyla ko.socket.send fonksiyonunu doğrudan çağırmak, yalnızca alt taşıma katmanına veri vermektir. Bu çağrının Godot'un üst seviye gönderim kuyruğunu, _up_total gibi oturum/ACK sayaçlarını veya paket oluşturma durumunu güncellediği kanıtlanmamıştır.
- **Düzeltme:** Önceki çalışma notlarında önerilen runtimeSocket.send(clientSocketId, bytesToBase64(frame)) yaklaşımı, istemciye ait oyun komutunu normal Godot gönderim yolundan geçirmek olarak sunulmamalıdır. Bu yalnızca alt WebSocket adaptörüne doğrudan gönderimdir; oturum senkronizasyonu kanıtlanmadan oyun komutu gönderim yöntemi olarak kullanılmayacaktır.

### 3. 111.txt için önceki analizden aktarılan transport kayıtları

- Kullanıcının bu konuşmada aktardığı önceki analiz, 111.txt içinde toplam 62 gönderim kaydı bulunduğunu bildiriyor:
  - 30 adet 0x04 ACK, 9 byte.
  - 28 adet 0x03 DATA, 28 byte.
  - 3 adet 0x03 DATA, 29 byte.
  - 1 adet 0x03 DATA, 25 byte.
- Aynı özet, bu kayıtların socket ID 3 üzerinden ve aynı _godot_js_wrapper_object_call / $f56560 sınırından geçtiğini; WASM stack gözleminde $f7421, $f2316, $f43550, $f9026 fonksiyonlarının da göründüğünü bildiriyor. Bu stack sıralaması tek başına doğrudan çağrı zinciri kanıtı olarak yorumlanmayacaktır.
- Aktarılan 28-byte DATA örneği:
  03 1c 83 00 00 00 00 00 00 aa 55 0d 00 a4 f0 f3 11 7e 43 70 97 fa 72 58 02 bc 55 aa
- Bu örnekte ilk byte 03 DATA tipidir; ardından gelen sekiz byte little-endian transport offset alanı olarak yorumlanmıştır. Sonraki iç çerçeve aa 55 ... 55 aa biçimindedir. İç çerçeve uzunluk alanı 0d 00 (=13) ve çevreleyen başlık/sonlandırıcılarla toplam iç çerçeve uzunluğu 19 byte olarak raporlanmıştır.
- Aktarılan ardışık DATA offset örnekleri 0x831c, 0x832f, 0x8342, 0x8355; artış her adımda 0x13 (=19) şeklindedir. Bu örnekler, transport offset artışının iç çerçevenin toplam byte uzunluğuyla uyumlu olduğunu gösterir.
- Bu kayıtların 62 adetlik sayımı ve örnekleri, önceki analizden aktarılan kanıttır; ham 111.txt bu ekleme sırasında yeniden okunmadığı için tekrar doğrulanmış sayılmamalıdır.

### 4. Entegrasyon mimarisi için sonuç

- **Kesinleşen:** Tarayıcıdaki çalışan Engine instance yakalandı; rtenv.ko.socket bulundu; socket.send hook'u gerçek istemci trafiğini gördü; örnek socket ID 3'tür.
- **Kesinleşen:** ko.socket.send alt seviye Base64 → byte → WebSocket adaptörüdür.
- **Kesinleşmeyen:** KO_Tracker'dan bu adaptöre doğrudan çağrı yapıldığında Godot'un _up_total, ACK/offset ve gönderim kuyruğunun doğru biçimde ilerlediği.
- **Kesinleşmeyen:** $f56560 parametrelerinden gerçek buffer pointer/length eşlemesinin çıkarıldığı; $f56560 WASM → JS sınırında gözlenen son köprü olarak kalmaktadır.
- **Kesinleşmeyen:** $f9026 → $f43550 → $f2316 → $f7421 → $f56560 ilişkilerinin tamamının statik call-site ve parametre veri akışıyla kanıtlandığı. Bu ilişki çalışma hipotezi/izleme hedefi olarak tutulmalı; tek bir stack görüntüsünden kesin çağrı grafiği ilan edilmemelidir.
- **Kesinleşmeyen:** İç aa55 ... 55aa verisinin oyun opcode/payload içeriği veya şifreleme dönüşümünün tam yeri.
- **Kesinleşmeyen:** Gelen WebSocket verisinden oyun paketine giden inbound decode zinciri.
- **Bir sonraki teknik hedef:** ko.socket.send üzerinden keyfi oyun verisi göndermek değil; mevcut istemci akışında Net.send(writer) çağrısının oluşturduğu Writer/Variant verisini ve _conn.send_payload çağrısını gözlemleyerek aynı üst seviye istemci API'sinin KO_Tracker komutlarına nasıl sunulacağını bulmak. Bu yol bulunmadan ham DATA/ACK gönderimi yapılmayacak.
## Yirminci aşama — İlgili WASM fonksiyon gövdeleri ve import imzası üzerinden çağrı ilişkilerinin netleştirilmesi

- İnceleme tarihi: 2026-12-08.
- Kaynaklar: index_wat_part_001.wat (WASM type/import bölümü); ko_functions.txt; ko_trace_functions.txt. Bu üç dosya GitHub main dalından okundu.

### 1. $a.Af import imzası

- index_wat_part_001.wat içinde import kaydı açıkça (import "a" "Af" (func $a.Af (type $t47))) biçimindedir.
- Aynı dosyanın type bölümünde $t47 imzası sekiz adet i32 parametre ve i32 dönüş değeri olarak tanımlıdır.
- **Kesin:** $a.Af, WASM modülünün JavaScript tarafındaki "a.Af" import fonksiyonudur; WASM tarafından sekiz i32 argümanla çağrılır ve i32 sonuç döndürür.
- İmza tek başına JavaScript implementasyonunun semantiğini veya bu sekiz argümanın buffer/length olarak yorumlandığını göstermez. Bu nedenle argümanların anlamı, import implementasyonu ve çağrı anındaki bellek değerleriyle ayrıca eşleştirilmelidir.

### 2. $f56560 gövdesi — import çağrısından önceki veri akışı

- ko_functions.txt ve ko_trace_functions.txt içindeki $f56560 gövdesinde altı i32 parametre vardır: $p0–$p5.
- Fonksiyon, $p1 + 164 adresindeki alanı $f576 çağrısına verir; diğer iki argüman olarak kendi stack alanındaki $l6+12 ve $l6+20 adreslerini geçirir. $f576 sonrasında bu stack alanlarının içerikleri okunur.
- $f56560, $a.Af çağrısından önce seçilen bir i32 değeri, $p3, $p4, sabit 458, stack adresi $l6+24, stack adresi $l6+16 ve sabit 459 değerlerini hazırlar. WASM import imzası sekiz parametre olduğundan, $f576 dönüş değeri de çağrı operand yığınının bir parçasıdır; tam argüman semantiği import implementasyonu görülmeden adlandırılmamalıdır.
- $a.Af dönüş değeri $p2'ye alınır. Negatif sonuçta $p5 durum alanına 5 yazılır ve $p0 çıktı yapısı sıfırlanır. Başarılı/negatif olmayan sonuçta $f8080 çağrısı $p0, dönüş değeri ve $l6+24 adresiyle yapılır.
- Fonksiyon ayrıca $l6+12 ve $l6+20 alanlarında tutulan referansları atomik azaltma ve gerekirse $Jf ile bırakma işlemleri yapar.
- **Kesin:** $f56560, $a.Af importunu çağıran altı parametreli WASM fonksiyonudur; çağrı öncesi stack üzerinde geçici alanlar ve yardımcı fonksiyon çıktıları hazırlar, import sonucunu da çıktı/durum yapısına aktarır.
- **Henüz kanıtlanmadı:** $p3/$p4'ün byte buffer pointer ve byte length olduğu; $l6+24 veya $l6+16 alanlarının gönderilecek veri buffer'ı olduğu; $a.Af çağrısının tek başına WebSocket.send'e denk geldiği. Bu eşlemeler yalnızca çalışma anı argüman/bellek ölçümü ve JS import implementasyonu ile doğrulanabilir.

### 3. Fonksiyonlar arası doğrudan çağrı kanıtı

- $f43550 gövdesinde $f2316'ya doğrudan call vardır. Çağrı operandları sırasıyla $p0, $l8+12 offsetinden okunan değer, $p1, $p3, $p4, $p5 ve sabit 0'dır. Bu, $f43550 → $f2316 doğrudan çağrı ilişkisini kanıtlar.
- $f9026 gövdesinde $f43550'ye doğrudan call yoktur. Bu gövdede $Uf tipli call_indirect dispatch, $f2513 ve yardımcı fonksiyon çağrıları bulunur.
- $f7421 gövdesinde de $f43550'ye doğrudan call yoktur. Bu gövdede $Uf tipli call_indirect dispatch, $f419 ve başka yardımcı çağrılar bulunur.
- **Düzeltme:** $f9026 → $f43550 → $f2316 → $f7421 → $f56560 şeklindeki tek bir doğrusal doğrudan çağrı zinciri, incelenen fonksiyon gövdeleriyle doğrulanmıyor. Doğrulanmış tek doğrudan bağlantı bu kümede $f43550 → $f2316'dır. $f9026 ve $f7421 içindeki dolaylı çağrıların hedefleri call_indirect tablo/çalışma anı hedefi çözülmeden bu zincire eklenmeyecektir.

### 4. Bu eklemenin teknik sonucu

- $f56560 için artık import imzası, altı parametreli fonksiyon imzası, $f576 sonrası stack alanları, $a.Af dönüşünün kullanımı ve $f8080 çıktı yoluna dair statik gövde bulguları raporda kayıtlıdır.
- $f56560'ın gönderilecek ham byte buffer'ının pointer/length çiftini doğrudan aldığı henüz kanıtlanmamıştır. Bu yüzden önceki hedef olan “parametrelerden buffer adresi + uzunluğu çıkarma” tamamlandı olarak işaretlenmemelidir.
- Bir sonraki hedef, $a.Af JavaScript implementasyonunun gerçek kodunu bulup sekiz i32 argümanının hangi sırayla wrapper nesnesi/metodu/argümanları temsil ettiğini çözmek; ardından yalnızca çağrı anında $p3/$p4 ve stack pointer alanlarını gözlemleyerek gerçek byte buffer ile ilişki kurmaktır.

## Yirmi birinci aşama — Canlı Engine yakalamasının rapor düzeltmesi ve oyun nesnesi keşif aracı

- İnceleme tarihi: 2026-12-08.
- Kaynaklar: 2026-12-08 tarihli canlı tarayıcı oturumunda kullanıcı tarafından doğrulanan `window.__KO_ENGINE_INSTANCE__`, `rtenv` ve `window.__KO_HUB__` yakalama sonuçları; GitHub main dalındaki `tamperbetik` ve `godot_runtime_probe.js` kaynakları.

### 1. Önceki aşamadaki hedef düzeltmesi

- Yirminci aşamanın son maddesinde `$a.Af` JavaScript implementasyonunu bulmak ve sekiz argümanı çözmek sonraki hedef olarak yazılmıştı.
- Bu hedef, sonraki canlı tarayıcı çalışmasında zaten tamamlandığı için güncel değildir. `$a.Af` implementasyonunu yeniden aramak, sekiz argümanlı wrapper sınırını yeniden keşfetmek veya WAT incelemesini baştan yapmak bu aşamanın hedefi değildir.
- Bu rapor düzeltmesi, daha sonraki canlı tarayıcı bulgusunu kayda alır; ancak konuşmada daha önce görülmüş çalışma zamanı argüman dökümü bu ekleme sırasında ham konsol çıktısından yeniden doğrulanmadığı için sayısal argüman eşlemesi burada tekrar üretilmemiştir.

### 2. Canlı Engine ve hub yakalaması

- Kullanıcı tarafından çalıştırılan document-start / raw sandbox hook'u ile `window.__KO_ENGINE_INSTANCE__` yakalandı.
- `__KO_ENGINE_INSTANCE__.rtenv` hazır bulundu; kullanıcı çıktısında runtime nesnesinin 40 own key içerdiği görüldü.
- `window.__KO_HUB__` de yakalandı.
- Geniş `Reflect.ownKeys` taraması iç içe nesnelerden birinde `RangeError: Too many properties to enumerate` ile durdu. Bu nedenle tüm runtime nesne ağacının tarandığı veya oyun nesnesinin bulunduğu iddia edilmeyecektir.
- Önceden doğrulanan `rtenv.ko.socket` ve `socket.send` gözlemi değişmemiştir: bu adaptör alt WebSocket taşıma katmanıdır; tek başına Godot'un üst seviye `Net.send(writer)` / `_conn.send_payload(writer.data)` yolunu temsil etmez.

### 3. Depodaki mevcut userscript'in durumu

- Main dalındaki `tamperbetik` dosyası sürüm 6.4'tür.
- Bu dosyada `ko-hub` olayının yakalanması, hub fonksiyonlarının sınırlı taranması ve `socket.send` izleme kodu vardır.
- Dosyada `__KO_ENGINE_INSTANCE__` yakalama veya Godot SceneTree/Node/karakter nesnesine erişim sağlayan bir runtime keşif katmanı bulunmamaktadır.
- Dolayısıyla canlı Engine yakalamasının tarayıcıda çalışmış olması, bunun mevcut 6.4 userscript'ine entegre edildiği anlamına gelmez.

### 4. Yeni salt-okunur keşif aracı

- `godot_runtime_probe.js` dosyası depoya eklendi.
- Araç `__KO_ENGINE_INSTANCE__`, `rtenv`, `rtenv.ko`, `rtenv.ko.socket`, `__KO_HUB__` ve erişilebilen session alanlarını sığ seviyede inceler.
- Alan descriptor'larını okur; getter çalıştırmaz, oyun metodu çağırmaz, oyun durumu değiştirmez ve ağ paketi göndermez.
- Geniş nesne ağacını özyinelemeli dolaşmaz. Bilinen aday alan adlarını descriptor üzerinden kontrol ederek önceki aşamadaki aşırı enumerasyon hatasını önlemeyi amaçlar.
- Araç çıktısı henüz canlı tarayıcıdan alınmadığından, bu aşamada SceneTree, root Node, player/character nesnesi veya GDScript çağrı API'si bulunduğu sonucuna varılmamıştır.

### 5. Güncel kesin sonuç ve tek kalan doğrulama

- Kesin: Engine instance, runtime ve KO hub canlı sayfada yakalanabiliyor.
- Kesin: Runtime nesnesi en az 40 own key içeriyor.
- Kesin: Depodaki 6.4 userscript bu yeni Engine yakalama akışını içermiyor.
- Henüz kanıtlanmadı: Runtime/hub içinden çalışan SceneTree/root Node veya karakter nesnesine erişim.
- Henüz kanıtlanmadı: Bu nesne üzerinden gerçek `Net.send(writer)` ya da `_conn.send_payload(writer.data)` çağrısını güvenli biçimde tetikleyebilen bir JS API.
- Bir sonraki ve tek gerekli deney, oyun açıkken `godot_runtime_probe.js` içeriğini Chrome DevTools Console'da çalıştırıp `[KO RUNTIME PROBE - READ ONLY]` çıktısını almaktır. Çıktı gelmeden yeni bir paket gönderim yöntemi veya oyun nesnesi varmış gibi raporlanmayacaktır.


## Yirmi ikinci aşama — WASM fonksiyon tablosu ve PackedByteArray aktarım import'u

- İnceleme tarihi: 2026-12-09.
- Kaynak: Kullanıcının canlı Worker/DevTools oturumunda paylaştığı `__KO_A_MODULE__`, `__ko_wasm_instance` ve `__ko_wasm_instance.exports.Uf` çıktıları.
- Bu aşama yalnızca gözlemlenen JavaScript glue kodunu ve WASM export/tablo yapısını kaydeder; oyun fonksiyonu çağrısı veya paket gönderimi denemesi yapılmamıştır.

### 1. `sf` fonksiyonunun gerçek görevi

Canlı modülde `__KO_A_MODULE__.sf` şu implementasyonla gözlemlendi:

```js
function _godot_js_wrapper_object_transfer_buffer(
  p_id, p_byte_arr, p_byte_arr_write, p_callback
) {
  if (ENVIRONMENT_IS_PTHREAD)
    return proxyToMainThread(
      184, 0, 1, p_id, p_byte_arr, p_byte_arr_write, p_callback
    );

  let obj = GodotJSWrapper.get_proxied_value(p_id);
  if (!GodotJSWrapper.isBuffer(obj)) return;

  if (ArrayBuffer.isView(obj) && !(obj instanceof Uint8Array))
    obj = new Uint8Array(obj.buffer);
  else if (obj instanceof ArrayBuffer)
    obj = new Uint8Array(obj);

  const resizePackedByteArrayAndOpenWrite =
    GodotRuntime.get_func(p_callback);

  const bytesPtr = resizePackedByteArrayAndOpenWrite(
    p_byte_arr, p_byte_arr_write, obj.length
  );

  (growMemViews(), HEAPU8).set(obj, bytesPtr);
}
```

Bu gözlemden kesinleşenler:

- `sf` fonksiyonu dört parametre alır (`sf.length === 4`).
- `p_id`, `GodotJSWrapper.get_proxied_value(p_id)` ile çözülen mevcut JavaScript buffer proxy kimliğidir.
- Çözülen nesne `GodotJSWrapper.isBuffer(obj)` kontrolünden geçmezse fonksiyon aktarımı yapmadan döner.
- `ArrayBuffer` veya uygun `ArrayBufferView`, `Uint8Array` görünümüne dönüştürülür.
- `p_callback`, `GodotRuntime.get_func(p_callback)` ile bir callback'e çevrilir. Bu callback `p_byte_arr`, `p_byte_arr_write` ve kaynak buffer uzunluğunu alarak PackedByteArray yazma belleğini açar/ayırır.
- Kaynak byte'lar `HEAPU8.set(obj, bytesPtr)` ile WASM belleğine kopyalanır.
- Dolayısıyla bu fonksiyon JS buffer → Godot PackedByteArray aktarım köprüsüdür; `Writer` oluşturduğu, `Net.send(writer)` çağırdığı veya ağ gönderimi yaptığı gösterilmemiştir.

### 2. Pthread proxy kodunun anlamı

- `ENVIRONMENT_IS_PTHREAD` dalında `proxyToMainThread(184, 0, 1, ...)` çağrısı vardır.
- Buradaki `184`, bu glue kodunda pthread ana thread proxy-dispatch çağrısının işlem/dispatch kimliği olarak kullanılır.
- Bu sayı bir oyun paket opcode'u, `Net.send` çağrı numarası veya ağ gönderim kanıtı değildir.
- Pthread dalındaki dispatch'in ana thread tarafındaki karşılığı ayrıca çözülmediğinden, proxy işleminin bütün iç akışı bu aşamada kesinleştirilmemiştir.

### 3. Canlı WASM instance export'ları ve `Uf` tablosu

Kullanıcının paylaştığı canlı çıktıda `__ko_wasm_instance.exports` altında 25 export görüldü:

```text
If, Jf, Kf, Lf, Mf, Nf, Of, Pf, Qf, Rf, Sf, Tf,
Uf, Vf, Wf, Xf, Yf, Zf, _f, $f, ag, bg, cg, dg, eg
```

- `Uf`, uzunluğu 86.833 olan bir `WebAssembly.Table` nesnesidir.
- Kullanıcı tablonun tüm indekslerini taradı: `Uf[0]` değeri `null`; `Uf[1]` ile `Uf[86832]` arasındaki 86.832 giriş fonksiyondur.
- Bu, `Uf`'un canlı instance'a ait büyük bir WASM fonksiyon tablosu olduğunu doğrular.
- Ancak yalnızca bu tarama, `GodotRuntime.get_func(p_callback)` implementasyonunun kesin olarak `Uf.get(p_callback)` kullandığını kanıtlamaz. Bu eşleme, glue kodundaki `GodotRuntime.get_func` tanımı görülerek doğrulanmalıdır.
- Export isimleri minify edilmiştir. Export listesindeki isimlerden tek başına hangi export'un belirli WAT fonksiyon indeksine karşılık geldiği çıkarılamaz.

### 4. Çalıştırılmaması gereken yanlış çağrı

Aşağıdaki deneme geçerli bir aktarım çağrısı olarak doğrulanmamıştır ve kullanılmamalıdır:

```js
__KO_A_MODULE__.sf(0, rawData, 0, 0);
__KO_A_MODULE__.sf(1, rawData, 0, 0);
```

Gerekçe:

- İlk argüman rastgele 0/1 değil, daha önce wrapper tarafından kaydedilmiş geçerli bir buffer proxy kimliği olmalıdır.
- İkinci ve üçüncü argümanlar keyfî byte dizisi ve sıfır değil, Godot tarafındaki PackedByteArray/write bağlamına ait geçerli değerlerdir.
- Dördüncü argüman rastgele bir sayı değil, PackedByteArray yazma belleğini açan geçerli callback indeksidir.
- Bu dört girdinin geçerli değerleri mevcut kanıtlardan çıkarılamamıştır. Yanlış değerlerle çağrı yapmak aktarımı sağlamaz ve hata/etkisiz dönüş oluşturabilir.

### 5. Güncel kesin sonuç ve açık kalanlar

- Kesin: `sf` bir JS buffer'ını mevcut Godot PackedByteArray belleğine kopyalayan transfer import'udur.
- Kesin: `sf` doğrudan `Writer` veya `Net.send(writer)` arayüzü değildir.
- Kesin: pthread dalındaki `184` tek başına ağ gönderim anlamına gelmez.
- Kesin: canlı WASM instance'ın `Uf` export'u 86.833 slotludur; slot 0 null, diğer 86.832 slot fonksiyondur.
- Henüz kanıtlanmadı: `GodotRuntime.get_func` fonksiyonunun hangi tabloyu ve indeks dönüşümünü kullandığı.
- Henüz kanıtlanmadı: `sf` üzerinden geçerli bir PackedByteArray oluşturulduktan sonra bunun bir `Writer` nesnesine yerleştirilip `Net.send(writer)` yoluna teslim edilmesi.
- Henüz kanıtlanmadı: Tarayıcı JavaScript'inden canlı Godot `Net` nesnesine erişip üst seviye gönderim metodunu çağıran bir API.
- Bu aşama, daha önce raporlanan gerçek WebSocket gönderim zincirini veya `Net.send(writer)` hedefini değiştirmez; yalnızca buffer transfer katmanını açıklığa kavuşturur.


## Yirmi üçüncü aşama — Tracker köprüsünün araştırma notlarına göre düzeltilmesi

- İnceleme tarihi: 2026-12-10.
- Güncellenen dosyalar: `tamperbetik` ve `tracker.py`.
- Bu güncelleme, önceki aşamalarda doğrulanmış çalışma zamanı sınırlarını esas alır. Ham WebSocket gönderimi veya Godot oturum/ACK durumunu elle ilerletme eklenmemiştir.

### 1. Tampermonkey v6.5

- `tamperbetik` sürümü 6.4'ten 6.5'e yükseltildi.
- Canlı Engine yakalama bulgusuyla uyumlu doğru global ad `window.__KO_ENGINE_INSTANCE__` kullanılarak salt-okunur runtime tanısı eklendi.
- Tanı, yalnızca own/prototype data descriptor alanlarını okur; getter çalıştırmaz ve oyun metodu çağırmaz. Şu alanların varlığını raporlar: Engine, `rtenv`, `rtenv.ko`, `rtenv.ko.socket`, `rtenv.ko.socket.send`.
- Engine henüz hazır değilse bir dakikaya kadar saniyede bir yeniden kontrol edilir. Tanı `runtime_probe` mesajı olarak mevcut HTTP köprüsüne iletilir.
- Konsol ve durum API'si için `koTrackerRuntimeProbe()` / `koTracker.runtime()` eklendi.
- Önceki dosyada bulunan ancak etkin bir çağrı yolunda kullanılmayan deneysel dış transport ofseti, gövde sayacı kaydırma, anahtar/CRC/şifreleme ve `shiftGameFrame` kodu kaldırıldı. Bu kodlar gerçek Godot gönderim kuyruğuyla ilişkilendirilmemişti ve doğrudan paket gönderim API'si oluşturmuyordu.
- Yanıltıcı yorum, `ko-hub` olayı bulunmadığında doğrudan WebSocket gönderimi yapıldığı izlenimini vermeyecek şekilde düzeltildi.

### 2. Python Tracker

- `handle_bridge_message()`, `runtime_probe` mesajını alıp Engine ve `socket.send` varlığını kaydeder ve konsola yazar.
- Köprü durum satırında oyun WebSocket bağlantısının yanında Engine/socket adaptörü tanısı gösterilir.
- Otomatik loot eylemi için Python tarafındaki ifade “komut gönderildi” yerine “komut kuyruğa alındı” olarak düzeltildi. Böylece kuyruğa ekleme, tarayıcıya teslim ve oyun sunucusu onayı birbirinden ayrılır.
- Başarılı `loot_action` sonucu “istemci eylem API'sine aktarıldı” olarak etiketlenir; userscript'in döndürdüğü sonuç sunucu kabulü olarak gösterilmez.

### 3. Korunan teknik sınır

- `rtenv.ko.socket.send(id, base64)` hâlâ alt WebSocket adaptörüdür; doğrudan çağrı Godot `Net.send(writer)` / `_conn.send_payload(writer.data)` yolunu veya `_up_total` / ACK sayaçlarını güncellediği anlamına gelmez.
- `sf` hâlâ JS buffer → Godot PackedByteArray aktarım import'udur; Writer veya Net.send API'si değildir.
- Bu nedenle `send_raw_bytes`, ham DATA/ACK üretimi veya sayaç taklidi eklenmedi. Mevcut doğrulanmış `loot_action` → `koLootAction` istemci eylem yolu korunmuştur.
- Henüz kanıtlanmayan tek kritik bağlantı, Tracker komutunun gerçek Godot `Net.send(writer)` / `_conn.send_payload(writer.data)` çağrısına istemci içinden nasıl aktarılacağıdır. Bu API bulunmadan ham paket gönderimi “tamamlandı” sayılmayacaktır.

### 4. Doğrulama durumu

- Tampermonkey v6.5 kaynak metni JavaScript derleyici kontrolünden geçirildi; sözdizimi başarılıdır.
- Güncelleme, mevcut HTTP komut kuyruğunu ve WebSocket gözlem kayıtlarını korur.
- Canlı tarayıcıda runtime tanısının gerçek çıktısı henüz bu kod güncellemesi sonrasında alınmadı; Engine/socket sonucu çalışma zamanı testiyle doğrulanmalıdır.


## Yirmi dördüncü aşama — Godot socket adapter kayıt kimliklerinin salt-okunur tespiti

2026-12-10 tarihinde `tamperbetik` 6.6'ya yükseltildi. Önceki runtime probe yalnızca
`rtenv.ko.socket.send` fonksiyonunun varlığını gösteriyordu; gerçek adapter socket
kimliklerini göstermiyordu.

Yeni probe şu alanları yalnızca own-property data descriptor'larından okur:

- `rtenv.ko.socket` nesnesinin kendi alan adları ve alan türleri,
- `rtenv.ko.socket.sockets` kayıt nesnesinin varlığı ve anahtarları,
- her kayıt için gerçek registry anahtarı (adapter socket ID),
- kayıt nesnesinin alan adları,
- `entry.ws` varlığı, URL ve descriptor olarak okunabiliyorsa readyState.

Getter'lar çalıştırılmaz; `socket.send` veya `WebSocket.send` çağrılmaz; hiçbir oyun
paketi gönderilmez. Bu nedenle bu aşama yalnızca gerçek adapter ID'sini ve kayıt
şemasını gözlemlemek içindir.

`tracker.py`, runtime probe geldiğinde adapter socket ID listesini ve her kayıt
nesnesinin tanı verisini konsola yazacak şekilde güncellendi.

**Commitler**
- `tamperbetik` v6.6 runtime registry probe: `c0c1ffad6cd4f10df1e2c26e8a713e8d81b8b326`
- `tamperbetik` sürüm numarası 6.6: `e882e3fa7035ef405b4fddaaee831a5c3c9f9bb0`
- `tracker.py` adapter ID tanı logu: `9d4f00498939acf4699b0fb1a496e0eb11930840`

**Henüz doğrulanmayanlar:** Probe'un gerçek tarayıcıdan döndürdüğü socket ID, kayıt
şemasının canlı karşılığı ve bu ID ile gönderilecek verinin doğru formatı. Bu yüzden
`rtenv.ko.socket.send(id, base64)` henüz çağrılmadı. Registry ID'si ve byte
formatı doğrulanmadan otomatik gönderim eklenmedi.

## Yirmi beşinci aşama — Kaydedilmiş DATA paketlerinde offset artışının çapraz doğrulaması

- İnceleme tarihi: 2026-12-10.
- Kaynak: Depodaki `çıktı.txt` dosyasında bulunan üç ardışık gerçek `[KO SEND]` kaydı.
- Bu aşama yeni trafik üretmez; kayıtlı WebSocket gönderimlerini byte düzeyinde yeniden hesaplar.

### 1. Üç ardışık DATA kaydı

| Kayıt | WebSocket toplam uzunluğu | DATA offset (LE) | İç uzunluk alanı | İç çerçeve toplamı |
|---|---:|---:|---:|---:|
| 1 | 28 | `0x011437` | `0x000D` = 13 | 19 |
| 2 | 28 | `0x01144A` | `0x000D` = 13 | 19 |
| 3 | 28 | `0x01145D` | `0x000D` = 13 | 19 |

Her kaydın yapısı:
- 1 byte DATA tipi: `03`
- 8 byte little-endian offset
- İç çerçeve: `AA 55` + 2 byte little-endian uzunluk + 13 byte payload + `55 AA`
- İç çerçeve toplamı: 2 + 2 + 13 + 2 = 19 byte
- WebSocket'e verilen toplam: 1 + 8 + 19 = 28 byte

### 2. Offset hesabı

Kaydedilmiş değerler doğrudan şu eşitliği veriyor:

```text
0x011437 + 0x13 = 0x01144A
0x01144A + 0x13 = 0x01145D
```

Burada `0x13` = 19 byte, yani tam olarak iç `AA55 ... 55AA` çerçevesinin toplam uzunluğudur. Dış `03 + 8-byte offset` başlığı (9 byte) offset artışına dahil değildir.

### 3. Güncellenmiş kesinlik sınırı

- **Kesin, kayıtla doğrulandı:** DATA offset alanı bu örneklerde 8 byte little-endian biçimindedir.
- **Kesin, üç ardışık örnekle doğrulandı:** Sonraki DATA offset'i, önceki offset'e iç çerçevenin toplam uzunluğu eklenerek ilerliyor.
- **Kesin:** `0x000D` uzunluk alanı payload uzunluğunu ifade ediyor; iç çerçevenin toplamı payload + 6 byte.
- **Henüz doğrudan eşleştirilmedi:** Bu wire offset'in Godot içindeki belirli `_up_total` alanıyla birebir aynı bellek değişkeni olduğu. Paket örüntüsü sayaç davranışını kanıtlar; bellek alanı eşlemesi ayrı bir kaynak/runtime kanıtıdır.
- **Henüz çözülmedi:** Doğrudan `rtenv.ko.socket.send` çağrısı yapıldığında istemcinin kendi kuyruğu ve sayaçları da ilerletilecek mi? Mevcut adaptör kodu bunu yapmıyor; yalnızca Base64'ü byte dizisine çevirip WebSocket'e verir.
- **Uygulama kararı:** Sabit/eski offset kullanılarak otomatik DATA üretimi yapılmayacak. Gerçek oturumun anlık offset'i ve istemcinin gönderim kuyruğu senkronize edilmeden yalnızca doğru frame biçimini üretmek yeterli değildir.

### 4. Önceki notlarla ilişki

Bu aşama, önceki 111.txt özetindeki `0x831C → 0x832F → 0x8342 → 0x8355` örneklerinde görülen +19 davranışını bağımsız bir kaydedilmiş örnekle daha doğrular. Önceki 62 kayıt sayısını veya ACK alanlarının semantiğini yeniden doğruladığı iddia edilmemektedir.


## Yirmi altıncı aşama — Loot payload üreticisi ve senkronize olmayan gönderimin engellenmesi

- İnceleme tarihi: 2026-12-10.
- Güncellenen dosya: `tamperbetik`.
- Kaynak: Dokuzuncu/onuncu aşamalarda kaydedilmiş gerçek 682180 kutu akışı; yirmi beşinci aşamadaki DATA çerçeve/offset ölçümleri.

### 1. Uygulama payload'larının kesin üretimi

- Kutu açma: `24 + uint32LE(bundle_id)`, toplam 5 byte.
- Eşya alma: `26 + uint32LE(bundle_id) + uint32LE(item_id)`, toplam 9 byte.
- Bu biçimler 682180 kutusuna ait ham giden paketlerle doğrulanmıştır:
  - `24 c4 68 0a 00`
  - `26 c4 68 0a 00 58 c6 98 16`
  - `26 c4 68 0a 00 00 e9 a4 35`

### 2. Tam DATA çerçevesi üreticisi

`tamperbetik` içine iki ayrı üretim katmanı eklendi:

- `buildLootApplicationPayload(action, payload)`: doğrulanmış 5/9 byte oyun payload'ını üretir.
- `buildDataFrame(payloadBytes, offset)`: `03 + uint64LE(offset) + AA55 + uint16LE(payload_length) + payload + 55AA` biçiminde tam DATA frame'i üretir.
- `page.koTrackerBuildLootFrame(action, payload, offset)` salt üretim/tanı API'sidir; hex, Base64, iç çerçeve uzunluğu ve sonraki offset hesabını döndürür. Ağ gönderimi yapmaz.

### 3. Yanlış doğrudan gönderimin engellenmesi

Önceki `sendLootThroughGameSocket` 5/9 byte uygulama payload'ını Base64 yapıp doğrudan `rtenv.ko.socket.send` fonksiyonuna veriyordu. Bu, gözlenen tam DATA wire formatı değildi ve istemcinin `_up_total` / ACK kuyruğunu güncellemiyordu.

Bu nedenle doğrudan ham uygulama payload'ı gönderimi kaldırıldı. Loot komutu mevcut HTTP komut kuyruğundan geldiğinde fonksiyon artık açık hata döndürerek gönderimi durdurur. Böylece Tracker yanlış formatta paketi sessizce WebSocket'e yollamaz.

### 4. Kesin sınır

- Kesin: uygulama seviyesindeki 0x24 ve 0x26 payload biçimleri.
- Kesin: kayıtlarda görülen DATA dış çerçeve ve offset artış kuralı.
- Eklendi: doğru alanları alan, belirtilen offset ile DATA frame'i üreten salt üretici.
- Henüz tamamlanmadı: canlı Godot transport'un gerçek gönderim kuyruğu, `_up_total`, ACK ve replay durumunu güncelleyen istemci içi çağrı noktasının bulunması/çağrılması.
- Bu nedenle üretilen DATA frame'i şu an otomatik gönderilmez. Sabit, tahmini veya yalnızca son gözlenen paketten türetilen offset ile gönderim yapılmaz.

### 5. Kod değişikliği

- Commit: `c632d357d0115e64bc97442e482c82ad0d5b8793`.
- `tamperbetik` dosyası yeniden okundu; eski `socket.send(GAME_SOCKET_ID, base64)` ham payload çağrısının kaldırıldığı ve güvenli durdurma kontrolünün bulunduğu doğrulandı.


## Yirmi yedinci aşama — 29 byte'lık WebSocket verisinin WASM belleğindeki Base64 karşılığı

- İnceleme tarihi: 2026-12-10.
- Kanıt kaynağı: Kullanıcının Chrome DevTools üzerinden paylaştığı WASM bellek arama / runtime inceleme çıktısı ve önceki WebSocket gönderim yakalaması.
- Bu bölüm, 29 byte'lık örnekle ilgili daha önce yapılmış incelemeyi kalıcılaştırır. Aynı bellek araması ve Base64 eşlemesi yeniden yaptırılmamalıdır.

### 1. WASM belleğinde bulunan aday metin

Runtime incelemesinde şu değerler raporlandı:

| Alan | Gözlenen değer |
|---|---|
| `candidateAddress` | `0x14EE6A60` |
| `candidateString` | `A0BBAAAAAAAAqlUOAFfaV28ZyBTEK077COILVao=H` |
| `methodName` | `s` |
| `var0Fields` | `[351169120, 7, 40, 0, 0, 0, 0, 366722784]` |

Metin sonundaki `H` karakteri Base64 metninin parçası olarak değerlendirilmedi; bellekte metnin hemen ardından gelen byte olarak ayrıştırıldı. Böylece aday Base64 metni:

```text
A0BBAAAAAAAAqlUOAFfaV28ZyBTEK077COILVao=
```

olarak belirlendi.

### 2. WebSocket payload ile eşleşme

- Aday Base64 metni 40 karakterdir ve çözümlemesi 29 byte üretir.
- Çözülen 29 byte, daha önce WebSocket gönderiminde yakalanan 29 byte'lık veriyle eşleşmiştir.
- Bu nedenle `0x14EE6A60` adresindeki metin, söz konusu 29 byte'lık WebSocket verisinin Base64 gösterimiyle **içerik bakımından eşleşen** WASM bellek adayıdır.
- Bu bulgu, önceki aşamada kaydedilen farklı örneğe (`BNmkAAAAAAAA` → 9 byte) ait değildir; 9 byte'lık örnekle karıştırılmamalıdır.

### 3. Aynı wrapper çağrısına ait olma durumu

Bu runtime görüntüsünde `methodName: "s"` ve `var0Fields` değerleri de raporlanmıştır. Ancak raporlanan değerler, tek başlarına `0x14EE6A60` adresinin aynı `$f56560` / `$a.Af` çağrısındaki ikinci Variant'ın string veri alanı olduğunu kanıtlamaz.

Özellikle:

- `$f56560` içindeki `$a.Af` parametre eşlemesi daha önce çözülmüştür: `$p3` Variant işaretçilerinden oluşan argüman dizisinin adresidir (`p_args`), `$p4` argüman sayısıdır (`p_argc`).
- `var0Fields` içindeki `7` ve `40` değerleri, mevcut kanıtla doğrudan `$p3` ve `$p4` olarak sınıflandırılamaz.
- `candidateAddress` ile çağrı çerçevesindeki ikinci Variant işaretçisi arasında doğrudan pointer/veri akışı eşlemesi henüz gösterilmemiştir.
- Önceki aşamada kanıtlanan `obj.send(3, "BNmkAAAAAAAA")` çağrısı ayrı, 9 byte'lık bir örnektir; bu çağrının argümanları 29 byte'lık örneğe genellenemez.

### 4. Güncellenmiş kanıt durumu

**Kesinleşen:**
- `0x14EE6A60` adresinde 29 byte'lık WebSocket verisiyle Base64 çözümlemesi bakımından eşleşen metin bulundu.
- Base64 metninin sonundaki `H` karakteri metin dışı komşu byte olarak ayrıldı.
- Bu örnek, daha önce raporlanan 9 byte'lık `BNmkAAAAAAAA` örneğinden farklıdır.

**Kısmen ilişkilendirilen, ancak doğrudan pointer bağı eksik:**
- Aday metnin bulunduğu runtime görüntüsünde `methodName: "s"` ve `var0Fields` değerleri de gözlendi.

**Henüz kanıtlanmayan:**
- `0x14EE6A60` adresinin aynı wrapper çağrısında `obj[method](...args)` fonksiyonuna verilen ikinci argümanın kaynak adresi olması.
- Bu metnin hangi WASM fonksiyonu / bellek yazma işlemi tarafından oluşturulduğu.
- Base64 metninin öncesindeki oyun verisi ve olası şifreleme/dönüşüm noktası.
- Bu 29 byte'lık örneğin belirli bir loot/kutu eylemine ait olduğu.

### 5. Sonraki inceleme için tekrar etmeme kuralı

- 29 byte'lık WebSocket payload yakalaması, Base64 çözümlemesi ve `0x14EE6A60` aday metin eşleşmesi tamamlanmış bulgulardır; yeniden yaptırılmayacaktır.
- `$f6705` callback eşlemesi, STRING Variant davranışı ve eski 9 byte'lık örnek de önceki aşamalarda belgelenmiştir; tekrar açılmayacaktır.
- Kalan dar hedef, mevcut runtime kanıtını kullanarak `0x14EE6A60` adresindeki metni ilgili wrapper çağrısının Variant argümanına bağlamak ve metni oluşturan önceki WASM veri akışını bulmaktır.


## Yirmi sekizinci aşama — f2316 → f7421 dolaylı gönderim hedefinin parametre aktarımı

- İnceleme tarihi: 2026-12-10.
- Kaynaklar: ko_functions.txt, ko_trace_functions.txt; önceki aşamalarda kaydedilmiş gerçek WASM çağrı stack'i.
- Bu aşama, 27. aşamadaki 0x14EEA60 Base64 eşleşmesini yeniden incelemez. Amaç, mevcut wrapper çağrısına ulaşan parametre yolunu statik WAT ile daraltmaktır.

### 1. Doğrudan çağrı noktaları

- $f43550 gövdesinde call $f2316 açıkça bulunur. Bu, $f43550 → $f2316 bağlantısının doğrudan WAT çağrısı olduğunu doğrular.
- ko_trace_functions.txt içindeki tam $f2316 gövdesinde iki ayrı call $f7421 noktası bulundu. Dolayısıyla $f2316 → $f7421 bağlantısı da doğrudan WAT çağrısıyla doğrulanmıştır.
- Çağrı noktalarından birinde $f7421'e verilen altı parametre sırasıyla $p4, $p5, $l12, eski $p3, $l7+472 ve $l7+460 değerleridir. Çağrı öncesindeki $l8 alanından yüklenen değer, çevreleyen kontrol akışının stack sonucudur; altı parametreli çağrı argümanı olarak sayılmamıştır.

### 2. f7421 içindeki iki farklı dispatch yolu

$f7421 imzası altı adet i32 parametredir ve $f56560 ile aynı WASM fonksiyon tipini ($t6) kullanır.

- İlk dal, $p0 adresindeki ilk i32 değerinin 24 olup olmadığını kontrol eder.
- Bu dalda nesne işaretçisinin vtable alanından (p0 → load → offset 56) fonksiyon tablosu indeksi alınır ve call_indirect $Uf (type $t6) çalıştırılır.
- Bu dolaylı çağrıya verilen altı argüman sırası: yerel sonuç alanı $l6, $p0, $p1, $p2, $p3, $p5.
- İkinci dalda ise $f419 ile başka bir kayıt/çağrı girdisi hazırlanır; fonksiyon tablosu hedefi bu kaydın içinden okunarak yine call_indirect yapılır. Bu ikinci dalın argüman yerleşimi ilk daldan farklıdır.

### 3. Runtime stack ile eşleştirme ve yeni parametre bağı

Önceki gerçek gönderim stack'inde $f7421 çerçevesinin hemen altında/üstünde $f56560 çerçevesi gözlenmişti; $f56560 da $t6 imzasına sahiptir. Bu nedenle runtime'da gözlenen $f7421 dolaylı çağrısının hedefinin $f56560 olduğu, statik call_indirect yapısıyla uyumludur. Hedef eşlemesi çalışma zamanı stack kanıtına dayanır; yalnızca ortak fonksiyon tipi hedef kimliğini kanıtlamaz.

Eğer ilgili gönderim çağrısı $f7421'in p0.load == 24 dalından geçtiyse, dolaylı çağrı argümanlarının konumları nedeniyle:

- $f56560.$p3 ← $f7421.$p2
- $f56560.$p4 ← $f7421.$p3

Önceki aşamalarda $f56560 için doğrulanan eşleme $p3 = Variant işaretçileri dizisinin taban adresi (p_args), $p4 = argüman sayısı (p_argc) olduğundan, bu dalda p_args ve p_argc değerlerinin sırasıyla $f7421'in $p2/$p3 parametrelerinden taşındığı sonucuna varılır.

Bu eşleme dal koşuluna bağlıdır. 27. aşamadaki 29 byte örneğinin aynı çağrısında $f7421 için p0.load == 24 koşulunun gerçekten sağlandığı henüz ayrı bir runtime değeriyle kaydedilmemiştir. Bu nedenle bu aktarım, statik dal içindeki kesin parametre eşlemesi; ilgili örnek için ise henüz runtime'da doğrulanmamış koşullu bağlantıdır.

### 4. f9026 sınırı

- $f9026 gövdesinde $f43550 adına doğrudan call bulunmaz; gövde call_indirect $Uf (type $t6) kullanır.
- Önceki runtime stack'i $f9026 ve $f43550 çerçevelerini aynı gönderim çağrısında gösterir. Bu nedenle bu örnekteki bağlantı çalışma zamanı stack'iyle desteklenir; statik doğrudan çağrı olarak adlandırılmamalıdır.
- Güncel kanıtla zincirin sınıflandırması:
  - Doğrudan WAT çağrısı: $f43550 → $f2316.
  - Doğrudan WAT çağrısı: $f2316 → $f7421.
  - Dolaylı WAT dispatch + runtime hedef kanıtı: $f7421 → $f56560.
  - Runtime stack ile gözlenen, statik hedefi henüz eşlenmemiş dolaylı dispatch: $f9026 → $f43550.

### 5. Güncellenmiş kanıt durumu

**Kesinleşen:**
- $f43550 → $f2316 ve $f2316 → $f7421 doğrudan çağrı noktaları WAT gövdelerinde mevcuttur.
- $f7421 içinde p0.load == 24 dalı ve bu dalda vtable offset 56 üzerinden yapılan call_indirect vardır.
- Bu dolaylı çağrının fonksiyon tipi $t6; $f56560 da aynı altı-i32 fonksiyon tipindedir.
- Önceki runtime stack, ilgili gerçek WebSocket gönderiminde $f7421 ve $f56560 çerçevelerini birlikte göstermiştir.
- 24 dalında $f56560.p3/p4 parametrelerine sırasıyla $f7421.p2/p3 aktarılır.

**Henüz kanıtlanmayan:**
- 29 byte'lık örnekte $f7421'in kesin olarak p0.load == 24 dalına girdiği.
- $f7421.p2 / $f56560.p3 (`p_args`) içindeki ilgili Variant ile 0x14EEA60 adresindeki Base64 metni arasında doğrudan pointer bağı.
- p_args[1] Variant işaretçisinin ve onun STRING payload alanının gerçek çalışma zamanı adresi.
- Base64 metnini oluşturan önceki WASM yazma/dönüşüm işlemi ve ham oyun byte'larının kaynak adresi/uzunluğu.
- $f9026 içindeki dolaylı çağrının statik tablo girdisi ve $f43550 hedef eşlemesi.

### 6. Sonraki dar runtime doğrulaması

Yeni yakalamada tekrar Base64 araması veya 29 byte eşlemesi yapılmamalıdır. Yalnızca aynı gönderim çağrısı durdurulduğunda:

1. $f7421 çerçevesinde $p0 ve [$p0] değerini okuyup 24 dalının seçilip seçilmediğini kaydet.
2. Aynı çerçevede $p2 ve $p3 değerlerini kaydet.
3. $f56560 çerçevesinde $p3 ve $p4 değerlerinin bunlarla birebir eşleştiğini doğrula.
4. $p4 dizisinin ilk iki Variant işaretçisini ve ikinci Variant'ın ilk i32 tür alanını oku; yalnızca ikinci Variant STRING ise onun payload pointer/uzunluğunu izle.
5. Bu Variant payload adresinin 0x14EEA60 adayıyla ilişkisini pointer/veri içeriği düzeyinde test et; eşitlik yoksa aynı örnek olduğu varsayılmamalıdır.

Bu aşama, 29 byte'lık örneğin içeriğini tekrar bulmaya değil, daha önce bulunan örneğin çağrı argüman dizisine hangi parametrelerle ulaştığını doğrulamaya yöneliktir.



## Yirmi dokuzuncu aşama — p_args adresinin f2316 içindeki kaynak alanına kadar izlenmesi

- İnceleme tarihi: 2026-12-10.
- Kaynaklar: `ko_trace_functions.txt` içindeki tam `$f2316` gövdesi; `ko_functions.txt` içindeki `$f7421` ve `$f56560` imzaları/gövdeleri.
- Bu aşama, 28. aşamadaki koşullu parametre aktarımını düzeltip daha alt seviyedeki kaynak alanına kadar izler. 27. aşamadaki Base64/29-byte eşleşmesi tekrarlanmamıştır.

### 1. Çağrı noktasındaki kesin argümanlar

`$f2316` içindeki ilgili `call $f7421` öncesinde altı argüman sırasıyla şu değerlerdir:

1. `$p4`
2. `$p5`
3. `$l12`
4. yerel `$p3`
5. `$l7 + 472`
6. `$l7 + 460`

Buradaki dördüncü argüman, `$f2316` fonksiyonunun girişte aldığı `$p3` parametresi olarak yorumlanmamalıdır. İlgili kod yolunda yerel `$p3`, çağrıdan önce tekrar atanır.

### 2. Yerel p3'ün yeniden atanması

Çağrıdan önceki belirleyici WAT dizisi:

```wat
local.get $p5
i32.const 2
i32.shl
i32.add
local.tee $p5
i32.load offset=4
local.tee $p3
```

Bu noktada yerel `$p3`, o anda `$p5`'in gösterdiği adresten `offset=4` alanı okunarak elde edilir. Dolayısıyla `$f7421.p3`'e aktarılan değer, doğrudan `$f2316.p3` giriş parametresinin kendisi değildir; bir önceki tablo/kayıt erişiminden çıkarılan pointer/değer adayıdır.

### 3. Bu değerin daha önceki kaynak yolu

Aynı kod yolunda:

- `$p5`, önce `$p1 + 444` adresinden yüklenen taban değerine ayarlanır.
- `$l7 + 788` alanından alınan indeks, 4-byte ölçeğiyle kullanılarak bu tablodan bir kayıt/işaretçi okunur.
- Okunan kaydın `offset=4` alanı döngü sınırını belirleyen değer olarak kullanılır.
- Döngü sonunda yeni indeks hesaplanır; tablo içindeki ilgili kayıt adresi yeniden oluşturulur.
- Bu kayıttan alınan `offset=4` alanı yerel `$p3`'e atanır ve `$f7421` çağrısına dördüncü argüman olarak verilir.

Bu kod, `$f7421.p3`'ün `$f2316`'daki kayıt/tablo erişiminden türetildiğini kanıtlar. Ancak yalnızca bu WAT kesiti, kaydın semantik adını veya alanın doğrudan bir Variant dizisi olup olmadığını kanıtlamaz.

### 4. Wrapper'a uzanan koşullu aktarımın güncel eşlemesi

Eğer `$f7421` çağrısı `[$p0] == 24` dalından geçerse, önceki aşamada çözülen dolaylı çağrı argümanları nedeniyle:

- `$f56560.p3 ← $f7421.p2 ← $f2316.l12`
- `$f56560.p4 ← $f7421.p3 ← $f2316` içinde kayıt/tablo erişiminden yeniden atanmış yerel `$p3`

Önceden doğrulanan `$f56560` eşlemesinde `p3` Variant işaretçileri dizisi taban adresidir (`p_args`), `p4` ise argüman sayısıdır (`p_argc`). Bu nedenle `$f2316.l12`, `p_args` taban adresine; yeniden atanmış yerel `$p3` ise wrapper argüman sayısına (`p_argc`) giden statik adaylardır. Bağlantı, `$f7421`'in 24 dalının seçilmesi koşuluna bağlıdır; 29-byte örnekte bu dalın runtime'da seçildiği henüz ayrıca doğrulanmamıştır.

### 5. Kanıt sınırları ve düzeltme

**Kesinleşen:**
- `$f2316` çağrı noktasında `$f7421`'e verilen dördüncü argüman yerel `$p3`'tür.
- Bu yerel `$p3`,  çağrıdan hemen önce `$p5` tabanlı bir adresten `offset=4` yüklenerek yeniden atanır.
- İlgili kod yolunda `$p5`,  `$p1 + 444` alanından alınan tablo tabanıyla başlatılır; indeksleme ve kayıt alanı okumalarıyla kaynak değer türetilir.
- `$f7421`'in 24 dalı seçilirse bu değer `$f56560.p4`'e, `$l12` ise `$f56560.p3`'e aktarılır.

**Henüz kanıtlanmayan:**
- Bu kayıt alanının semantik olarak Variant pointer dizisi olduğunun kesinliği.
- Bu kod yolundaki `$f7421` çağrısında `[$p0] == 24` koşulunun gerçek 29-byte gönderim için sağlanması.
- Türetilen pointer'ın `0x14EE6A60` Base64 metninin adresine veya onun içeriğine doğrudan eşit/bağlı olması.
- `$l12`'nin gerçek örnekteki sayısal değeri ve dizideki elemanların Variant türleri.

**Düzeltme notu:** 28. aşamadaki `$f56560.p4 ← $f7421.p3) aktarım eşlemesi doğrudur; ancak bunu `$f2316`'nın giriş parametresi `$p3`'ü olarak okumak doğru değildir. Burada aktarılan değer, `$f2316) gövdesinde yeniden atanmış yerel `$p3`'tür.



## Otuzuncu aşama — p_args / p_argc sırasının düzeltilmesi ve Variant işaretçilerinin kaynağı

- İnceleme tarihi: 2026-12-10.
- Kaynaklar: `index_wat_part_001.wat` içindeki `$f2316` çağrı noktası; `ko_trace_functions.txt` içindeki tam `$f2316` gövdesi; `ko_functions.txt` içindeki `$f7421` ve `$f56560` gövdeleri; Godot JavaScriptBridge C++ çağrı sözleşmesi.
- Bu aşama, önceki aşamalardaki `$f56560.p3/p4` anlamlarını düzeltir. Önceki metinde bu iki parametre ters adlandırılmıştı.

### 1. Kesin C++ parametre sırası

Godot JavaScriptBridge tarafındaki bildirim ve `JavaScriptObjectImpl::callp()` çağrısı şu sırayı verir:

```cpp
godot_js_wrapper_object_call(
    int p_id,
    const char *p_method,
    void **p_args,
    int p_argc,
    GodotJSWrapperVariant2JSCallback p_variant2js_callback,
    godot_js_wrapper_ex *p_cb_rval,
    void **p_lock,
    GodotJSWrapperFreeLockCallback p_lock_callback
);
```

Kaynak: https://github.com/godotengine/godot/blob/4.5-stable/platform/web/javascript_bridge_singleton.cpp

Buna göre `$f56560` içindeki `call $a.Af` çağrısında:
- `$f56560.p3` = `p_args`, yani `const Variant **` işaretçi dizisinin taban adresi.
- `$f56560.p4` = `p_argc`, yani argüman sayısı.

Önceki rapordaki “p3=argüman sayısı, p4=p_args” açıklaması yanlıştı; bu aşama ile düzeltilmiştir.

### 2. f7421 üzerinden gerçek parametre aktarımı

`$f7421`'in `[$p0] == 24` dalındaki `call_indirect` çağrısı, hedef fonksiyona sırasıyla `$l6`, `$f7421.p0`, `$f7421.p1`, `$f7421.p2`, `$f7421.p3` ve `$f7421.p5` değerlerini verir.

Çalışma zamanı stack'inde bu dolaylı hedefin `$f56560` olduğu görülmüştür. Bu dalda:
- `$f56560.p3 ← $f7421.p2`
- `$f56560.p4 ← $f7421.p3`

C++ imzasıyla birlikte okunduğunda `$f7421.p2` = `p_args`, `$f7421.p3` = `p_argc` olur.

### 3. f2316 çağrı noktasından p_args kaynağı

`$f2316`'nın ilgili `call $f7421) noktasındaki altı argüman, fonksiyon imzasına göre şöyledir:

- `$f7421.p0 ← $f2316) yerel `$p4`
- `$f7421.p1 ← $f2316) yerel `$p5)
- `$f7421.p2 ← $f2316.l12)
- `$f7421.p3 ← $f2316) gövdesinde yeniden atanmış yerel `$p3`
- `$f7421.p4 ← $l7 + 472)
- `$f7421.p5 ← $l7 + 460)

`$l8` üzerinden önceden stack'te bulunan değer, altı parametreli çağrının argümanı değildir; çağrıdan sonra kullanılmak üzere stack'te kalır. Parametre eşlemesi çağrıdan hemen önceki altı değere göre yapılmıştır.

### 4. l12'nin Variant işaretçi dizisi olarak oluşturulması

`$f2316` gövdesinde `$l12`, şu WAT dizisiyle hazırlanır:

```wat
local.get $l17
local.get $l9
i32.const 24
i32.mul
i32.add
i32.const 0
local.get $p1
i32.load offset=156
select
local.set $l12
```

Koşula bağlı olarak `$l17 + $l9 * 24` adresi `$l12`'ye yazılır; koşul sağlanmazsa sıfır seçilir.

Sonraki argüman kurma döngüsünde her eleman için şu yazma yapılır:

```wat
local.get $l12
local.get $l8
i32.const 2
i32.shl
i32.add
local.get $l18
local.get $l13
i32.const 16777215
i32.and
i32.const 24
i32.mul
i32.add
i32.store
```

Bu işlem `$l12 + i * 4` konumuna bir 32-bit işaretçi yazar. Hedef adres, seçilmiş Variant havuzunun tabanı `$l18` üzerine 24-byte Variant kayıt adımı eklenerek hesaplanır.

Böylece:
- `$l12`, oyun byte tamponu değil, Variant işaretçilerinden oluşan `p_args` dizisidir.
- Dizinin her elemanı bir Variant kaydına işaret eder.
- İkinci argümanın Variant işaretçisi `*(uint32_t *)($l12 + 4)` konumundadır.
- Variant tür kodu, ilgili Variant işaretçisinin gösterdiği kaydın başlangıcındadır.

### 5. p_argc aktarımı ve kanıt sınırı

`$f2316` çağrı noktasındaki yeniden atanmış yerel `$p3`, `$f7421.p3`'e; 24 dalı ve `$f56560` hedefi seçildiğinde de `$f56560.p4`'e aktarılır. C++ çağrı sözleşmesi bu parametreyi `p_argc` olarak tanımlar. Dolayısıyla yerel `$p3`, wrapper çağrısının argüman sayısıdır.

Bu aşamada `p_args` dizisinin kaynağı ve elemanlarının Variant havuzundaki adres hesaplaması statik olarak çözüldü. Gerçek 29-byte gönderim için `p_args[1]`'in sayısal pointer değeri ve ikinci Variant'ın tür/payload adresi henüz runtime'da eşleştirilmedi.

### 6. Sonuç ve önceki aşamalar için düzeltme

**Yeni kesin sonuç:** `$f2316.l12 → $f7421.p2 → $f56560.p3) zinciri `p_args` dizisini taşır. Yeniden atanmış `$f2316.p3 → $f7421.p3 → $f56560.p4) zinciri ise `p_argc`'yi taşır.

**Düzeltme:** 28. ve 29. aşamalarda `$f56560.p3` ile `$f56560.p4`'ün görevleri ters yazılmıştı. Bu bölümdeki C++ çağrı imzası ve WAT parametre aktarımı esas alınmalıdır.

**Bir sonraki hedef:** `p_args[1]` işaretçisinin gösterdiği 24-byte Variant kaydının türünü ve STRING ise payload'ının `0x14EE6A60) adresindeki Base64 metniyle bağlantısını çözmek. Base64 metnini veya 29-byte WebSocket örneğini yeniden yakalamak gerekmiyor.


## Otuz birinci aşama — callback 458'in STRING dönüşüm kolu ve UTF-8 çıktı alanı

- İnceleme tarihi: 2026-12-10.
- Kaynak: `index_wat_part_003.wat`, `$f6705` fonksiyon gövdesi, dosya içi satır 608347; Godot JavaScriptBridge `JavaScriptObjectImpl::_variant2js` kaynak kodu.
- Callback 458 → `$f6705` eşlemesi beşinci aşamada zaten fonksiyon tablosu üzerinden kanıtlanmıştı. Bu aşama callback'in STRING kolunu, çıktı ve lock alanlarına kadar açar.

### 1. Callback'in giriş parametreleri

`$f6705` imzası:

```wat
(func $f6705 (type $t10)
  (param $p0 i32)
  (param $p1 i32)
  (param $p2 i32)
  (param $p3 i32)
  (result i32)
```

Önceden çözülen C++ callback sözleşmesiyle eşleme:
- `$p0` = `p_args`, Variant işaretçileri dizisi.
- `$p1` = `p_pos`, dönüştürülecek argümanın sıfır tabanlı indeksi.
- `$p2` = `r_val`, JavaScript'e aktarılacak dönüşüm değerinin exchange alanı.
- `$p3` = `p_lock`, geçici kaynak sahipliğinin yazıldığı çıktı adresi.

Fonksiyonun başlangıcındaki WAT, `$p_args[p_pos]` erişimini doğrudan yapar:

```wat
local.get $p0
local.get $p1
i32.const 2
i32.shl
i32.add
i32.load
local.tee $p0
i32.load
local.tee $p1
i32.const 1
i32.sub
br_table $B5 $B4 $B3 $B2 $B1
```

İlk yükleme seçilen Variant işaretçisini, ikinci yükleme Variant tür kodunu alır. Ardından tür koduna göre dönüşüm dalı seçilir.

### 2. STRING türü için somut dönüşüm

Godot Variant tür kodu 4 olan STRING kolu `$B2` dalıdır. Bu dal:
- Geçici CharString sahipliğini oluşturmak için ayırma/kurulum çağrılarını yapar.
- Seçilen Variant'ın String içeriğini UTF-8 CharString biçimine dönüştürür.
- Oluşturulan CharString'ın veri pointer'ını `$p2` ile gösterilen `r_val` exchange alanına yazar.
- CharString sahibi nesnenin pointer'ını `$p3` ile gösterilen `p_lock` alanına yazar; böylece çağrı tamamlandıktan sonra kaynak doğru callback ile serbest bırakılabilir.

Bu düzen Godot C++ kaynak kodundaki STRING koluyla eşleşir:

```cpp
case Variant::STRING: {
    CharString *cs = memnew(CharString(v->operator String().utf8()));
    r_val->p = (void *)cs->get_data();
    *p_lock = (void *)cs;
} break;
```

Kaynak: https://github.com/godotengine/godot/blob/4.5-stable/platform/web/javascript_bridge_singleton.cpp

### 3. Bu bulgunun 29-byte gönderim açısından anlamı

**Kesinleşen:**
- Callback 458'in gerçek hedefi `$f6705`'tir.
- `$f6705`, `p_args[p_pos]` içinden Variant işaretçisini seçer ve Variant tür koduna göre dönüşüm uygular.
- Variant STRING (tür 4) ise Godot String → UTF-8 CharString dönüşümü yapılır.
- UTF-8 verisinin pointer'ı `r_val` exchange alanına; geçici CharString sahipliği `p_lock` alanına yazılır.

**Henüz kanıtlanmayan:**
- 29-byte WebSocket gönderiminde callback'in hangi `p_pos` değeriyle çağrıldığı.
- O çağrıdaki seçilmiş Variant'ın gerçekten tür 4 (STRING) olup olmadığı.
- STRING kolunda `r_val->p` alanına yazılan pointer'ın `0x14EE6A60` olup olmadığı veya aynı Base64 metnini taşıyıp taşımadığı.
- Sonraki JavaScript wrapper katmanının bu UTF-8 verisini WebSocket'e hangi biçimde verdiği.

### 4. Kritik ayrım

`0x14EE6A60` adresinde bulunan Base64 metni, STRING kolundaki kaynak String'in belleğinde de bulunabilir, UTF-8 dönüşümüyle üretilen geçici CharString verisinde de bulunabilir. Yalnızca içerik eşleşmesi bu iki pointer'ın aynı olduğunu kanıtlamaz.

Dolayısıyla artık aradığımız kontrol noktaları nettir:
1. Callback 458 / `$f6705` çağrısında `$p0`, `$p1`, `$p2`, `$p3` değerleri.
2. `$p0 + $p1 * 4` konumundaki Variant işaretçisi ve işaretçinin gösterdiği tür kodu.
3. STRING kolu çalışıyorsa `*(uint32_t *)$p2` üzerinden alınan `r_val->p` pointer'ı.
4. Bu pointer'ın `0x14EE6A60` adresi ve 29-byte WebSocket içeriğiyle karşılaştırılması.

Bu kontroller yeni 29-byte yakalama veya Base64 araması değildir; daha önce bulunan gönderimin dönüşüm callback'indeki kaynak ve çıktı pointer'larını ayırt etmeye yöneliktir.


## Otuz ikinci aşama — 0x14EE6A60 adresinin callback exchange alanıyla eşleşmesi

- İnceleme tarihi: 2026-12-10.
- Kaynaklar: `$f56560` WAT gövdesi; Godot `library_godot_javascript_singleton.js` içindeki `godot_js_wrapper_object_call` döngüsü; önceki DevTools yakalamasındaki `$var6` bellek alanları.

### 1. f56560 içindeki exchange alanının kesin adresi

`$f56560`, `$a.Af` çağrısına şu stack alanlarını verir:
- `$l6 + 24`: `godot_js_wrapper_ex` exchange alanı.
- `$l6 + 16`: `p_lock` çıktı alanı.
- `$p0`: JavaScript çağrısının dönüş değerinin yazılacağı Variant hedefi.

Çağrıdan sonra WAT, `$a.Af` dönüş türünü ve aynı `$l6 + 24` exchange alanını `$f8080`'e verir; `$f8080` sonucu `$p0` Variant hedefine yazar. Bu nedenle `$p0` giriş argüman dizisi değildir; dönüş Variant hedefidir. WAT'ta `$p0` yalnızca `$a.Af` döndükten sonra `$f8080` çağrısıyla yazılır. Dolayısıyla breakpoint henüz `obj[method](...args)` içindeki WebSocket gönderimindeyken `$p0` alanları bu çağrının dönüşü değildir; `var0Fields[0]` içindeki `0x14EE6A60` değeri eski/stale içerik olabilir ve `p_args` olarak yorumlanmamalıdır. Bu örnekte anlamlı eşleşme `$l6 + 24` exchange alanındadır.

### 2. JavaScript wrapper'ın exchange alanını nasıl kullandığı

Godot JavaScript tarafındaki `godot_js_wrapper_object_call` uygulaması:
1. `i = 0 .. p_argc-1` döngüsü kurar.
2. Her turda `convert(p_args, i, p_exchange, p_lock)` çağırır.
3. Dönüş türü ve exchange içeriğinden JS argümanını oluşturur.
4. Varsa `freeLock(p_lock, type)` çağırır.
5. Döngü tamamlandıktan sonra `obj[method](...args)` çağrısını yapar.

Kaynak: https://github.com/godotengine/godot/blob/4.5-stable/platform/web/js/libs/library_godot_javascript_singleton.js

Dolayısıyla WebSocket gönderim breakpoint'i `obj[method](...args)` satırında durduğunda, `$l6 + 24` exchange alanı en son dönüştürülen argümanın dönüşüm değerini taşır. Son argüman STRING ise bu değer, `$f6705` STRING kolunun ürettiği UTF-8 CharString veri pointer'ıdır. Ancak JS wrapper, `variant2js` ile JS string kopyasını oluşturduktan hemen sonra `freeLock(p_lock, type)` çağırır; Godot `_free_lock` STRING için CharString nesnesini serbest bırakır. Bu nedenle WebSocket breakpoint'inde exchange içindeki pointer artık serbest bırakılmış geçici belleği gösterebilir; JS string kopyası ise yaşamaya devam eder. Pointer değerinin ve bellekte kalan metnin okunabilmesi, buffer'ın o anda hâlâ sahipli olduğu anlamına gelmez.

### 3. Önceden kaydedilmiş pointer eşleşmesi

29-byte örneğine ait önceki DevTools görüntüsünde:
- `$var6` bellek tabanı: `0xAC90F0`.
- `$var6` alan indeksi 6, yani `$var6 + 24`: `0x14EE6A60`.
- `0x14EE6A60` adresindeki içerik: `A0BBAAAAAAAAqlUOAFfaV28ZyBTEK077COILVao=` ve hemen ardından komşu `H` byte'ı.
- Bu Base64 metninin çözümü, önceki WebSocket yakalamasındaki 29 byte ile eşleşmiştir.

WAT'taki `$l6 + 24` = exchange eşlemesi ve DevTools'taki `$var6 + 24` = `0x14EE6A60` gözlemi birlikte değerlendirildiğinde, aday adres artık yalnızca rastgele bir WASM bellek metni değildir: aynı gönderim breakpoint'inde callback exchange alanının tuttuğu pointer değeriyle eşleşmektedir.

### 4. Kanıtın sınırı

**Kesinleşen:**
- `$f56560` exchange alanı `$l6 + 24`'tür.
- `$var6`, bu fonksiyon çerçevesindeki `$l6` yerel alanına karşılık gelir; `$var6 + 24` önceki yakalamada `0x14EE6A60` değerini taşımıştır.
- Bu adresin içeriği, 29-byte WebSocket payload'ının Base64 gösterimiyle eşleşmiştir.
- `$f6705` STRING kolu exchange alanına UTF-8 veri pointer'ı yazar; JS wrapper bu alanı her argüman dönüşümünde kullanır.

**Henüz tam kapatılmayan:**
- Aynı 29-byte çağrısında `p_argc`'nin sayısal değeri ve callback'in son `p_pos` indeksi bu dökümde ayrı bir değişken olarak kaydedilmemiştir. Bu nedenle pointer'ın son argümana ait olduğu wrapper döngüsünden çıkarılır; son argümanın sıfır tabanlı indeksi burada ayrıca sayısal olarak kanıtlanmış değildir.
- `methodName: "s"` adının o nesne üzerinde hangi minified JS fonksiyonuna eşlendiği, bu tek pointer eşleşmesinden tek başına çıkmaz.
- Base64 metninin decode edilerek 29 byte'a çevrildiği JS fonksiyonuna giden çağrı, bu aşamada henüz aynı runtime stack üzerinde doğrudan gösterilmemiştir.

### 5. Sonuç

`0x14EE6A60`, `$f56560` çağrısının `$l6 + 24` exchange alanındaki pointer değeriyle eşleşmiştir. Bu, 29-byte Base64 metnini callback dönüşüm katmanına bağlayan ilk doğrudan pointer eşleşmesidir. Bundan sonra izlenecek nokta, `methodName: "s"` ile çağrılan JS fonksiyonunun Base64 metnini hangi binary byte dizisine çevirdiğidir. Yeni Base64 araması veya 29-byte yakalaması gerekmemektedir.


## Otuz üçüncü aşama — Base64 metninden 29-byte WebSocket verisine giden yol

- İnceleme tarihi: 2026-12-10.
- Kaynaklar: önceki Myko Retro runtime incelemesinde kaydedilen `Platform.socket_send` ve `socket.send(id, text)` kodu; 27. aşamadaki 29-byte eşleşmesi; 32. aşamadaki `$l6 + 24` exchange pointer eşleşmesi; Godot JavaScript wrapper kaynak kodu.

### 1. Artık birbirinden ayrılan üç veri

Bu bulgular üç ayrı şeyi ayırıyor:

1. **Ham byte dizisi:** WebSocket'e giden 29 byte.
2. **Base64 metni:** `A0BBAAAAAAAAqlUOAFfaV28ZyBTEK077COILVao=`.
3. **WASM geçici UTF-8 pointer'ı:** `0x14EE6A60`, bu Base64 metnini taşıyan CharString verisinin pointer adayı.

`0x14EE6A60`, 29-byte ham WebSocket tamponu değildir. İçeriği Base64 metnidir; Base64 çözümü 29 byte üretir.

### 2. Godot → JavaScript dönüşüm zinciri

Önceki kaynak incelemesinde `Platform.socket_send(handle, bytes)` tarafının `Module.ko.socket.send(handle, Marshalls.raw_to_base64(bytes)) yolunu kullandığı kaydedilmişti.

Yeni statik/runtime bulgularıyla birleştirildiğinde akış şöyledir:

```text
Platform.socket_send(handle, bytes)
    ↓
Marshalls.raw_to_base64(bytes)
    ↓
Godot String Variant (Base64 metni)
    ↓
$f56560 → $a.Af / godot_js_wrapper_object_call
    ↓
callback 458 → $f6705
    ↓
STRING Variant → UTF-8 CharString
    ↓
JS wrapper variant2js → JavaScript string
    ↓
obj[method](...args)
    ↓
socket.send(id, text)
    ↓
fromBase64(text)
    ↓
entry.ws.send(decoded_bytes)
```

### 3. 29-byte örneğiyle eşleşme

Önceki runtime incelemesinde bulunan `0x14EE6A60` metni, sondaki komşu `H` byte'ı hariç tutulduğunda 40 karakterlik Base64 metnidir. Çözümü 29 byte üretir ve daha önce yakalanmış WebSocket payload'ıyla birebir eşleşir.

32. aşamada aynı adresin `$f56560` exchange alanındaki pointer değeri olduğu belirlendi. Godot JS wrapper'ın argüman döngüsü, her argümanı callback 458 ile dönüştürüp sonrasında `obj[method](...args)` çağrısını yaptığı için bu pointer, çağrının son dönüştürülen argümanına ait UTF-8 veri pointer'ıyla uyumludur.

Önceki runtime kaynak incelemesinde `socket.send(id, text)` fonksiyonunun iki parametre aldığı ve `entry.ws.send(fromBase64(text)) çağrısını yaptığı da doğrulanmıştı. Bu nedenle son argümanın Base64 `text` olması, 29-byte sonuçla güçlü biçimde örtüşür.

### 4. Kanıt sınıflandırması

**Kesinleşen:**
- `0x14EE6A60` içeriği, 29-byte WebSocket verisinin Base64 gösterimidir.
- `0x14EE6A60`, aynı gönderim breakpoint'inde `$f56560` exchange alanının pointer değeriyle eşleşmiştir.
- Callback 458 / `$f6705`, STRING Variant'ı UTF-8 CharString'a dönüştürür; JS wrapper bu veriden JavaScript string oluşturur.
- Godot kaynak yolunda `Marshalls.raw_to_base64(bytes)` kullanımı, Base64 metninin ham byte dizisinden üretildiğini açıklar.
- Runtime'da incelenen `socket.send(id, text)` uygulaması Base64 metnini `fromBase64(text)` ile çözüp elde edilen byte dizisini WebSocket'e verir.

**Güçlü biçimde desteklenen, ancak tek breakpoint'te tam kapatılmayan:**
- 29-byte örnekte `methodName: "s"` çağrısının kaynakta incelenen iki parametreli `socket.send(id, text)` fonksiyonunun minified property karşılığı olması.
- Bu çağrıda `p_argc = 2` ve `p_pos = 1` olması. Exchange alanının son dönüştürülen argümanı tuttuğu görülüyor; fakat aynı 29-byte görüntüsünde argc/index ayrı ayrı kaydedilmemişti.

**Henüz bilinmeyen:**
- `Platform.socket_send`'e giren `bytes` tamponunun gerçek WASM adresi ve uzunluğu.
- `Marshalls.raw_to_base64(bytes)` öncesinde byte dizisine uygulanan paketleme/şifreleme işleminin tam fonksiyon zinciri.
- Bu 29-byte örneğin hangi oyun eylemine ait olduğu.

### 5. Sonuç

29-byte WebSocket verisi ile `0x14EE6A60` Base64 metni arasındaki ilişki artık yalnızca içerik eşleşmesi değil: aday metnin pointer'ı, gerçek gönderim sırasında kullanılan Godot-JS exchange alanında da görülmüştür. Bu, Base64 metninin JS tarafındaki gönderim fonksiyonuna taşındığına dair doğrudan bellek kanıtıdır.

Bu noktadan sonraki araştırma Base64/JS wrapper katmanını tekrar incelememeli; `Platform.socket_send`'e verilen ham `bytes` tamponunun kaynağına ve `Marshalls.raw_to_base64` öncesindeki dönüşüm zincirine odaklanmalıdır.


## Otuz dördüncü aşama — raw_to_base64 öncesindeki PackedByteArray tamponunun adres/uzunluk formülü

- İnceleme tarihi: 2026-12-10.
- Kaynaklar (Godot 4.5-stable):
  - `core_bind.cpp`: https://github.com/godotengine/godot/blob/4.5-stable/core/core_bind.cpp
  - `variant.h`: https://github.com/godotengine/godot/blob/4.5-stable/core/variant/variant.h
  - `variant_internal.h`: https://github.com/godotengine/godot/blob/4.5-stable/core/variant/variant_internal.h
  - `vector.h`: https://github.com/godotengine/godot/blob/4.5-stable/core/templates/vector.h
  - `cowdata.h`: https://github.com/godotengine/godot/blob/4.5-stable/core/templates/cowdata.h
  - `safe_refcount.h`: https://github.com/godotengine/godot/blob/4.5-stable/core/templates/safe_refcount.h

### 1. raw_to_base64'in gerçek yaptığı işlem

Godot C++ kaynak kodundaki uygulama:

```cpp
String Marshalls::raw_to_base64(const Vector<uint8_t> &p_arr) {
    String ret = CryptoCore::b64_encode_str(p_arr.ptr(), p_arr.size());
    ERR_FAIL_COND_V(ret.is_empty(), ret);
    return ret;
}
```

Bu, Base64 encoder'a doğrudan iki değer verildiğini kanıtlar:
- `p_arr.ptr()`: Base64'e çevrilen ham byte tamponunun adresi.
- `p_arr.size()`: ham byte tamponunun uzunluğu.

Kaynak: https://github.com/godotengine/godot/blob/4.5-stable/core/core_bind.cpp

29-byte örneğinde Base64 çözümü 29 byte verdiği için `p_arr.size()` beklenen değeri 29'dur. Bu, Base64 metninin uzunluğu olan 40 ile karıştırılmamalıdır.

### 2. Godot 4.5-stable Vector/CowData bellek yerleşimi

Godot 4.5-stable `Vector<T>`, önce boş `VectorWriteProxy<T> write` üyesini, ardından `CowData<T> _cowdata` üyesini içerir. Boş proxy üyesi bir byte yer kaplar; `CowData` 4-byte hizalandığı için `_cowdata._ptr` WASM32 Vector nesnesinde offset 4'e gelir.

`CowData<T>` 4.5-stable sürümünde capacity alanı içermez. Başlık düzeni:
- `SafeNumeric<USize>` refcount: offset 0.
- `USize` size: offset 8.
- `T[]` veri: `DATA_OFFSET`.

`USize = uint64_t` olduğundan `SIZE_OFFSET = 8`. `DATA_OFFSET`, `SIZE_OFFSET + sizeof(USize)` değerinin `alignof(max_align_t)`'a hizalanmasıdır. WASM32 hedefinde `alignof(max_align_t) = 16` ise `DATA_OFFSET = 16`; bu durumda size alanı data pointer'ından 8 byte öncededir.

`p_arr`, yani `Vector<uint8_t>` nesnesinin adresi elde edildiğinde:

```text
raw_ptr = *(uint32_t *)(p_arr + 4)
length  = *(uint64_t *)(raw_ptr - 8)   // DATA_OFFSET=16 ise
```

Genel, hizalamadan bağımsız formül:

```text
length = *(uint64_t *)(raw_ptr - DATA_OFFSET + SIZE_OFFSET)
```

### 3. PackedByteArray Variant üzerinden p_arr adresi

Godot 4.5-stable Variant'da `PACKED_BYTE_ARRAY`, `Variant::PackedArrayRef<uint8_t>` kullanır. `VariantInternal::get_byte_array()`,  Variant'ın `_data.packed_array` pointer'ından PackedArrayRef içindeki `Vector<uint8_t> array` üyesine ulaşır.

WASM32 düzeninde:
- Variant tür alanı offset 0'dadır; 8-byte hizalı `_data` alanındaki `packed_array` pointer'ı offset 8'dedir.
- `PackedArrayRefBase`, vtable pointer'ı ve 4-byte `SafeRefCount` nedeniyle 8 byte'tır.
- `Vector<uint8_t>` üyesi PackedArrayRef içinde offset 8'de başlar.
- Vector içindeki `_cowdata._ptr` offset 4'tedir.

Buna göre `V`, `PACKED_BYTE_ARRAY` Variant kaydının adresiyse:

```text
packed_ref = *(uint32_t *)(V + 8)
p_arr      = packed_ref + 8
raw_ptr    = *(uint32_t *)(p_arr + 4)
```

Birleştirilmiş ifade:

```text
raw_ptr = *(uint32_t *)(*(uint32_t *)(V + 8) + 12)
```

`DATA_OFFSET = 16` doğrulandığında uzunluk `*(uint64_t *)(raw_ptr - 8)` adresinden okunur. WASM32 hedefindeki `max_align_t` hizalaması doğrulanmadan `-8` kısa yolu kesin varsayılmamalı; sembolik formül her durumda geçerlidir.

### 4. Bu aşamada çözülen ve eksik kalan

**Kesinleşen:**
- `Marshalls.raw_to_base64`, `PackedByteArray`'in gerçek pointer ve size değerlerini Base64 encoder'a verir.
- Ham tamponun uzunluğu 29-byte örneğinde 29'dur.
- PackedByteArray Variant → PackedArrayRef → Vector → CowData → ham data pointer zincirinin kaynak kod düzeyindeki yapısı çözüldü.
- `Vector<uint8_t>` nesnesi elde edilirse gerçek byte pointer'ı ve uzunluğu doğrudan hesaplanabilir.

**Henüz elde edilmeyen:**
- 29-byte gönderime ait `Platform.socket_send` çağrısında `Marshalls.raw_to_base64`'e verilen PackedByteArray Variant adresi `V`.
- Bu nedenle gerçek WASM ham tampon adresi `raw_ptr` henüz sayısal olarak bulunmadı.

**Sonraki hedef:** GDScript `Platform.socket_send(handle, bytes)` çağrısındaki `bytes` Variant adresini, `Marshalls.raw_to_base64` çağrısına girerken tespit etmek. Bu tek adres bulunduğunda yukarıdaki kaynak-kod tabanlı formülle 29 byte'ın gerçek WASM pointer'ı ve uzunluğu hesaplanabilir.


## Otuz beşinci aşama — $f6705 doğrudan çağrı noktalarının kaynak Variant eşlemesi

- İnceleme tarihi: 2026-12-10.
- Kaynak: `index_wat_part_019.wat`, doğrudan çağrı noktaları ve çevrelerindeki WAT gövdeleri.
- Önceki aşamada listelenen beş doğrudan `call $f6705` noktası hedefli olarak açıldı. Amaç, çağrılara verilen kaynak Variant işaretçilerinin hangi parametrelerden geldiğini ayırmak ve bunları yanlışlıkla gerçek WebSocket gönderim çağrısıyla eşitlememektir.

### 1. Doğrudan çağrıların somut argüman eşlemesi

| Çağıran | WAT satırı | `$f6705` için p_args | p_pos | Kaynak Variant |
|---|---:|---|---:|---|
| `$f56512` | 536136 | `$l3 + 52` | 0 | `$l3 + 56` adresindeki yerel kayıt |
| `$f56629` | 543884 | `$l4 + 4` | 0 | çağıranın `$p1` parametresi |
| `$f56629` | 543895 | `$l4` | 0 | çağıranın `$p2` parametresi |
| `$f56705` | 548873 | `$l4` | 0 | çağıranın `$p2` parametresi |
| `$f57024` | 578793 | `$l3 + 8` | 0 | çağıranın `$p2` parametresi |

Bu eşlemeler, her çağrıdan hemen önce stack üzerinde kurulan tek elemanlı Variant işaretçi dizilerinden çıkarılmıştır. Bu beş örnekte `p_pos=0`; dolayısıyla dönüştürülen kayıt ilgili tek elemanlı dizinin ilk elemanıdır.

### 2. Çağrı bazında ek kanıt

**`$f56512` — satır 536136**

- `$l3 + 52` konumuna `$l3 + 56` yazılır; bu adres `p_args[0]` olur.
- `$l3 + 56` yerel kaydının ilk 32-bit tür alanı önceden sıfırlanmıştır; devamındaki 16 byte veri alanına `$l5` yazılır.
- `$f6705` dönüşümü için exchange alanı `$l3 + 88`, lock alanı `$l3 + 84` olarak hazırlanır.
- Dönüşüm sonucu `$a.zf` çağrısına aktarılır.
- Bu yerel kaydın tür alanının sıfır olması, bu çağrıyı Variant STRING/Base64 kaynağı olarak tanımlamaya izin vermez.

**`$f56629` — satırlar 543884 ve 543895**

- İlk çağrıda kaynak işaretçi `$p1`, ikinci çağrıda `$p2`'dir.
- İki dönüşümün exchange alanları sırasıyla `$l4 + 24` ve `$l4 + 16`; lock alanları `$l4 + 12` ve `$l4 + 8`'dir.
- İki dönüştürülmüş değer `$a.Bf` çağrısına aktarılır.
- Bu fonksiyon iki Variant'ı JavaScript köprüsüne hazırlayan genel bir çağrı yoludur; bu parametrelerin hedef WebSocket gönderimindeki argümanlar olduğu statik gövdeden kanıtlanmış değildir.

**`$f56705` — satır 548873**

- Kaynak Variant işaretçisi çağıranın `$p2` parametresidir.
- Exchange `$l4 + 8`, lock `$l4 + 4` alanındadır.
- Dönüştürülmüş değer `$a._b` çağrısına verilir.
- Bu çağrı da tek başına hedef gönderim çağrısına bağlanmamıştır.

**`$f57024` — satır 578793**

- Kaynak Variant işaretçisi çağıranın `$p2` parametresidir.
- Exchange `$l3 + 16`, lock `$l3 + 12` alanındadır.
- Dönüşümden sonra fonksiyon `$f576` çağrısını yapar ve devamında `$a.Df` yoluna gider.
- Bu kullanım, `$f6705` dönüşümünün başka bir yardımcı işlemde de kullanıldığını gösterir; Base64 encoder olduğuna dair kanıt değildir.

### 3. Bu aşamanın gönderim araştırmasına etkisi

**Kesinleşen:**
- Beş doğrudan çağrı noktasının her birinde `p_args`, `p_pos`, kaynak Variant işaretçisi, exchange ve lock alanları WAT üzerinden eşleştirildi.
- Bu çağrıların hiçbiri yalnızca `call $f6705` içerdiği için 29-byte WebSocket gönderiminin kaynak Variant'ı olarak sınıflandırılamaz.
- `$f6705` genel Variant → JavaScript dönüşüm callback'idir; farklı çağıranlar tarafından farklı amaçlarla kullanılmaktadır.

**Henüz kanıtlanmayan:**
- Gerçek gönderim çağrısında `$f56560.p3` üzerinden taşınan `p_args` dizisinin runtime adresi.
- Bu dizinin ikinci elemanını gösteren `p_args[1]` Variant işaretçisinin sayısal değeri ve tür kodu.
- Bu Variant'ın STRING olması halinde UTF-8 dönüşüm pointer'ının `0x14EE6A60` ile aynı çağrıya ait olduğunun runtime eşlemesi.
- Önceki aşamalarda kaydedilen Base64 metninin ilk yazıldığı WASM talimatı.

### 4. Sonraki hedef — genel çağrı noktalarından gerçek gönderim frame'ine dönmek

Genel `$f6705` çağrı noktaları artık kaynak Variant eşlemesi bakımından ayrıştırıldı; bu beş fonksiyon üzerinde tekrar tarama yapılmamalı. Sonraki inceleme doğrudan gerçek gönderim anındaki `$f56560` frame'ine dönmelidir:

1. `$f56560.p3` ile taşınan `p_args` dizisinin gerçek runtime adresini kaydet.
2. `p_args[0]` ve `p_args[1]` işaretçilerini ayrı ayrı oku; 24-byte Variant kayıtlarının ilk 32-bit tür alanlarını karşılaştır.
3. İkinci Variant'ın tür kodunu doğrula. STRING ise callback 458 / `$f6705` çağrısında `p_pos=1` ve `r_val->p` değerini kaydet.
4. `r_val->p` değerini önceki gönderim breakpoint'inde görülen `0x14EE6A60` ile karşılaştır.
5. Bu pointer eşleşmesi sağlanırsa, aynı kaynak Variant'ın oluşturulduğu WASM fonksiyonuna geriye doğru git; Base64 metninin ilk yazıldığı işlemi orada ara.

Bu adımlar için yeni 29-byte örnek yakalamak veya Base64 metnini yeniden aramak gerekmiyor. WAT statik incelemesi bellek adresini ve runtime tür değerini tek başına veremediğinden, son iki eşlemenin debugger'da aynı gönderim çağrısı üzerinde alınması gerekir.


## Otuz altıncı aşama — Gerçek gönderim köprüsünde callback 458'in dolaylı çağrılması

- İnceleme tarihi: 2026-12-10.
- Kaynak: `index_wat_part_019.wat`, `$f56560` gövdesi; fonksiyon başlangıcı satır 540597.
- Bu aşama, 35. aşamadaki beş doğrudan `call $f6705` noktasının neden gerçek gönderim çağrısını tek başına temsil etmediğini netleştirir.

### 1. Gerçek gönderim köprüsünün çağrısı

`$f56560` imzası:

```wat
(func $f56560 (type $t6)
  (param $p0 i32) (param $p1 i32) (param $p2 i32)
  (param $p3 i32) (param $p4 i32) (param $p5 i32))
```

Fonksiyon gövdesinde `$a.Af` çağrısından hemen önce parametreler şu sırayla hazırlanır:

- Nesne/metot bağlamı: önceki `$f576` dönüşümünden gelen değer.
- Argüman işaretçi dizisi: `$p3`.
- Argüman sayısı: `$p4`.
- Dönüştürme callback tablo indeksi: `458`.
- Exchange alanı: `$l6 + 24`.
- Lock alanı: `$l6 + 16`.
- Serbest bırakma callback tablo indeksi: `459`.

Ardından `call $a.Af` yapılır. Bu düzen, gerçek gönderim köprüsünün `$f6705` fonksiyonunu doğrudan `call $f6705` komutuyla çağırmadığını; callback 458'i JavaScript wrapper'a vererek dönüşümün callback/fonksiyon tablosu üzerinden yapılmasını sağladığını gösterir.

### 2. Önceki beş doğrudan çağrıyla kritik fark

35. aşamada bulunan beş doğrudan `call $f6705` noktası, kendi yerel `p_args` dizilerini kurup callback'i doğrudan çağıran başka fonksiyonlardır. Gerçek gönderim yolu ise:

```text
$f56560
  → $a.Af
      → callback 458
          → function table
              → $f6705
```

Bu nedenle beş doğrudan çağrı noktasının kaynak Variant'ları, gerçek gönderim çağrısının `$p3` dizisindeki Variant'larla karıştırılmamalıdır. 35. aşamadaki eşlemeler geçerlidir; ancak hedef gönderim argümanının kaynağını belirlemezler.

### 3. Bu aşamada kesinleşen ve açık kalan

**Kesinleşen:**
- Gerçek gönderim köprüsü `$f56560` içinden `$a.Af` çağrısına callback indeksi 458 verilir.
- Aynı çağrıya `$p3` argüman dizisi, `$p4` argüman sayısı, exchange ve lock alanları aktarılır.
- `$f6705`, gerçek gönderim yolunda doğrudan çağrı değil, callback 458 üzerinden dolaylı çağrılan dönüşüm fonksiyonudur.
- Bu yüzden gerçek gönderim için incelenmesi gereken Variant dizisi `$f56560.p3`'tür; 35. aşamadaki diğer fonksiyonların yerel dizileri değildir.

**Henüz runtime ile doğrulanmayan:**
- Gerçek gönderimde `$p4`'ün sayısal değeri.
- `$p3[1]` işaretçisinin gerçek sayısal adresi ve gösterdiği Variant'ın tür kodu.
- Callback 458'in `p_pos=1) turunda `r_val->p` alanına yazdığı pointer'ın `0x14EE6A60) olup olmadığı.

### 4. Bir sonraki kesin kontrol

Yeni WAT taraması yerine gerçek gönderim breakpoint'inde `$f56560` frame'i açılmalı; `$p3` ve `$p4` okunmalıdır. `$p3) bir 32-bit işaretçi dizisidir: `p_args[0] = *(uint32_t*)($p3)`, `p_args[1] = *(uint32_t*)($p3+4)`. İkinci işaretçinin gösterdiği Variant'ın ilk 32-bit alanı tür kodudur. Callback 458'in ikinci turunda exchange alanındaki pointer, önceki `0x14EE6A60) değeriyle karşılaştırılmalıdır.

WAT tek başına bu runtime adreslerini veya tür değerlerini vermez. Dolayısıyla bu aşamada kaynak Variant'ın adresi ya da Base64 üretim talimatı bulunduğu iddia edilmiyor.


## Otuz yedinci aşama — kaynak STRING Variant payload pointer'ının UTF-8 exchange çıktısından ayrılması

- İnceleme tarihi: 2026-12-10.
- Kaynaklar:
  - `index_wat_part_019.wat`, `$f56560`: satır 540597.
  - `index_wat_part_003.wat`, `$f6705`: satır 608347.
  - `index_wat_part_001.wat`, `$f442`: başlangıç satırı 17378; STRING kolundaki `call $f360): satır 17496.
  - `index_wat_part_001.wat`, `$f576`: başlangıç satırı 57435.
  - `index_wat_part_021.wat`, `$e0` element tablosu: başlangıç satırı 735609.

### 1. İkinci Variant'ın seçilmesi

35. ve 36. aşamalardaki parametre eşlemesi esas alınır:
- `$f56560.p3` = `p_args`, Variant işaretçileri dizisinin adresi.
- `$f56560.p4` = `p_argc`, argüman sayısı.

`$f6705`, `p_args[p_pos]` işaretçisini `p_args + (p_pos << 2)` adresinden 32-bit pointer yükleyerek seçer. Dolayısıyla ikinci argüman için, callback'in gerçekten `p_pos=1` turunda olduğu doğrulanırsa:

```text
V2 = *(uint32_t *)(p_args + 4)
```

Bu formül statik olarak kesindir. Ancak hedef 29-byte çağrısında `p_argc=2` ve `p_pos=1` değerleri aynı runtime frame'inde henüz sayısal olarak kaydedilmedi; bunlar ayrıca doğrulanmalıdır.

### 2. STRING Variant'ın kaynak payload alanı

`$f6705`'in tür kodu 4 kolu, seçilmiş Variant'ı `$f442`'ye String dönüşümü için aktarır. `$f442`'nin tür 4 kolunda Variant adresine 8 eklenir ve bu alan `$f360` ile geçici String nesnesine kopyalanır:

```wat
local.get $p0
local.get $p1
i32.const 8
i32.add
call $f360
```

Bu talimatlar, String nesnesinin Variant kaydında offset 8'de başladığını gösterir.

Ardından `$f576`, geçici String nesnesinin ilk 32-bit alanını yükleyerek String karakter verisinin pointer'ını alır. Bu pointer'ın 8 byte öncesindeki 64-bit metadata'yı okur; alt 32 bit uzunluk olarak kullanılır. Karakterler 4 byte aralıkla okunduğu için kaynak Godot String verisi UTF-32 codepoint dizisidir.

İkinci Variant STRING ise kaynak bellek alanı şu şekilde hesaplanır:

```text
V2                 = *(uint32_t *)(p_args + 4)
source_string_obj = V2 + 8
source_data_ptr   = *(uint32_t *)source_string_obj
source_char_count = low32(*(uint64_t *)(source_data_ptr - 8))
```

Burada `source_data_ptr`, Variant'ın içindeki Godot String'in karakter verisi pointer'ıdır; `source_char_count` ise UTF-32 codepoint sayısıdır. Bunlar statik yerleşimden çıkarılan formüllerdir; sayısal runtime değerleri henüz elde edilmemiştir.

### 3. 0x14EE6A60 neden kaynak Variant pointer'ı değildir?

`$f6705`'in STRING kolu kaynak String'i `$f442` ile alır, sonra `$f576` üzerinden UTF-8 CharString üretir. Exchange alanına yazılan pointer, bu UTF-8 dönüşümünün çıktısıdır.

Bu nedenle önceki aşamalarda gönderim breakpoint'inde görülen `0x14EE6A60`:
- Base64 metnini taşıyan UTF-8 CharString pointer'ıdır.
- Kaynak Variant'ın offset 8 alanındaki String nesnesi değildir.
- Kaynak String'in UTF-32 karakter verisi pointer'ı `source_data_ptr` ile karıştırılmamalıdır.

İki bellek nesnesi aynı metni temsil edebilir; fakat dönüşüm ve kopyalama adımları nedeniyle pointer'larının aynı olduğu varsayılamaz. Böylece artık iki ayrı adres izlenmelidir: kaynak `source_data_ptr` ve exchange çıktısı `0x14EE6A60`.

### 4. Function-table kaydı ve dolaylı çağrı

22 WAT parçasının tamamında `$f56560` için doğrudan `call $f56560` bulunmadı. Fonksiyon, `index_wat_part_021.wat)'ın `$e0` element tablosunda kayıtlıdır. Segment `i32.const 1` ile başladığından ve `$f56560` listedeki 475. öğe olduğundan function-table slot'u 475'tir.

Bu kayıt, çağrının dolaylı function-table dispatch üzerinden gerçekleştiğini destekler. Slot bilgisi tek başına ilgili `call_indirect` çağrı noktasını veya runtime çağıranı belirlemez; bu eşleştirme açık kalır.

### 5. Kesinleşenler ve açık kalanlar

**Kesinleşen:**
- Gerçek gönderim köprüsündeki Variant dizisi `$f56560.p3`; `p4` argüman sayısıdır.
- İkinci Variant'ın statik seçme formülü `*(p_args + 4)`'tür; hedef çağrıda `p_pos=1` runtime'da doğrulanmalıdır.
- STRING Variant'ın içindeki String nesnesi Variant offset 8'dedir.
- Kaynak String payload'ı UTF-32 codepoint verisidir; `$f576` bunu UTF-8 CharString'a dönüştürür.
- `0x14EE6A60`, kaynak Variant payload pointer'ı değil, UTF-8 dönüşüm çıktısıdır.
- `$f56560`, `$e0` function table içinde slot 475'te kayıtlıdır ve WAT'ta doğrudan çağrı noktası yoktur.

**Henüz runtime'da elde edilmeyen:**
- Hedef gönderimde `$f56560.p3`, `$f56560.p4` ve `p_args[1]`'in sayısal değerleri.
- `p_args[1]` Variant tür kodu.
- STRING ise `source_data_ptr` ve `source_char_count` değerleri.
- Aynı çağrıda kaynak Variant ile `0x14EE6A60` UTF-8 exchange pointer'ı arasındaki doğrudan eşleşme.
- Slot 475'i çağıran kesin dolaylı dispatch noktası.

**Sonraki hedef:** Yeni Base64 veya 29-byte yakalaması yapmadan, gerçek gönderim breakpoint'inde `$f56560.p3`, `$f56560.p4`, `p_args[1]` ve Variant türünü birlikte kaydetmek. STRING ise `source_data_ptr` ve `source_char_count` okunmalı; callback 458'in `p_pos=1` turundaki exchange pointer'ı `0x14EE6A60` ile karşılaştırılmalıdır. Böylece kaynak Variant'ın kendisi, dönüştürülmüş UTF-8 çıktısından ayrı olarak tanımlanabilir.

## Otuz sekizinci aşama — f56629 Variant girişlerinin ayrıştırılması ve slot 475 dispatch sınırının doğrulanması

- İnceleme tarihi: 2026-12-10.
- Kaynaklar:
  - `index_wat_part_019.wat`, tam dosya (20.971.519 karakter; 796.438 satır).
  - `index_wat_part_019.wat`, `$f56629` gövdesi, yaklaşık satır 543.847–543.895.
  - `index_wat_part_021.wat`, `$e0` element segmenti.
- Bu aşamada 29-byte örneği, Base64 metni, `$f6705` gövdesi veya UTF-8 dönüşümü yeniden incelenmedi.

### 1. `$f56629` giriş Variant'larının gerçek stack yerleşimi

`$f56629` dört adet i32 parametre alır: `$p0`, `$p1`, `$p2`, `$p3`. Fonksiyonun başlangıcında:

- `$p1`, stack frame tabanı `$l4 + 4` adresine yazılır.
- `$p2`, stack frame tabanı `$l4` adresine yazılır.
- `$p3` sıfır değilse çağrı öncesinde byte olarak sıfırlanır.

İlk dönüşüm çağrısı için `$f6705`'e verilen kaynak dizi tabanı `$l4 + 4`, indeks 0'dır. Bu nedenle ilk dönüşümün kaynak Variant işaretçisi `$p1`'dir.

İkinci dönüşüm çağrısı için kaynak dizi tabanı `$l4`, indeks 0'dır. Bu nedenle ikinci dönüşümün kaynak Variant işaretçisi `$p2`'dir.

Her iki çağrıda da `$f6705` ayrı çıktı/cleanup alanları alır. Dönüşlerden sonra:

- İlk dönüşüm sonucu `$p1`'e alınır; ilk geçici nesne işaretçisi `$l5`'te tutulur.
- İkinci dönüşüm sonucu `$p2`'ye alınır; ikinci geçici nesne işaretçisi `$l7`'de tutulur.
- `$a.Bf`, bu iki dönüştürülmüş sonucu ve ilgili geçici nesne işaretçilerini birlikte alır.
- Fonksiyon, dönüşüm bayrakları set edilmişse iki geçici sonucu ayrı ayrı `$f6702` ile temizler.

Bu gövde, iki giriş Variant'ının birbirinden bağımsız dönüştürüldüğünü ve ardından aynı `$a.Bf` çağrısında birlikte kullanıldığını statik olarak kanıtlar.

### 2. `$f56629` ile gerçek gönderim Variant'ı arasındaki sınır

Bu bulgu `$f56629.p1` ve `$f56629.p2`'nin gerçek WebSocket gönderiminde kullanılan `$f56560.p3` dizisinin elemanları olduğunu kanıtlamaz. İki fonksiyonun çağrı/dispatch ilişkisi ve runtime pointer eşleşmesi gösterilmeden bu iki yol birleştirilmeyecektir.

Özellikle `$f56629`'un iki Variant'ı dönüştürmesi, `$f56560`'ın ikinci Variant'ının kaynağını açıklayan bir kanıt değildir; yalnızca karşılaştırma için ayrı bir dönüşüm örüntüsüdür.

### 3. `$f56560` için dolaylı çağrı aramasının sonucu

`index_wat_part_019.wat`'ın tam içeriğinde yapılan hedefli taramada:

- Doğrudan `call $f56560` bulunmadı.
- Doğrudan `call $f56629` bulunmadı.
- `call_indirect $Uf (type $t6)` biçiminde 76 çağrı noktası bulundu. `$f56560` da `$t6` tipindedir; ancak aynı WASM fonksiyon tipini paylaşmak, bu 76 noktanın herhangi birinin çalışma zamanında slot 475'i çağırdığını kanıtlamaz.
- Bu dolaylı çağrıların hedef indeksi, ilgili çağrı noktalarında stack'e önceden konmuş dinamik bir değer olarak verilir. Yalnızca `call_indirect` satırından veya fonksiyon tipinden slot 475'e ulaşan çağıran belirlenememektedir.

Dolayısıyla slot 475'in `$f56560`'a karşılık geldiği önceki element-table eşlemesi korunur; fakat bu aşamada slot 475'e runtime'da yönelen belirli bir çağıran fonksiyon tespit edilmiş değildir. `i32.const 475` metin eşleşmesi tek başına table index kanıtı sayılmamıştır; WAT'ta aynı sayısal sabit başka amaçlarla da kullanılabilir.

### 4. Güncel kesinlik tablosu

**Kesinleşen:**
- `$f56629.p1` ilk `$f6705` dönüşümünün kaynak Variant işaretçisidir.
- `$f56629.p2` ikinci `$f6705` dönüşümünün kaynak Variant işaretçisidir.
- İki dönüşüm ayrı stack alanları ve ayrı cleanup bayrakları kullanır.
- İki dönüşüm sonucu aynı `$a.Bf` çağrısına aktarılır.
- `$f56560` için `$t6` tipinde dolaylı çağrı adayları vardır; ancak statik tip eşleşmesi hedef slotu belirlemez.

**Henüz kanıtlanmayan:**
- `$f56629`'un gerçek çağıran fonksiyonu ve bu çağrının hangi runtime nesne/metod üzerinden yapıldığı.
- `$f56629.p1/p2` ile `$f56560.p3` dizisi arasında pointer veya nesne kimliği eşleşmesi.
- Slot 475'e yönelen belirli `call_indirect` noktasının çağıran fonksiyonu.
- Gerçek gönderim çağrısındaki ikinci Variant'ın sayısal adresi, tür kodu ve kaynak String oluşturucusu.
- Kaynak String'in ilk yazıldığı WASM işlemi.

### 5. Sonraki dar hedef

Bir sonraki inceleme `$f56560`'ın yalnızca `$t6` imzasını paylaşan tüm dolaylı çağrılara bakarak değil, slot 475'in çalışma zamanı hedef indeksini üreten vtable/dispatch alanını geriye doğru izleyerek yapılmalıdır.

Öncelik sırası:
1. Slot 475'i içeren `$e0` element-table sırasını ve table index başlangıcını sabit tut.
2. `$t6` imzalı `call_indirect` noktalarında çağrı indeksinin yüklendiği nesne/vtable alanını belirle.
3. Bu alanı 475'e eşitleyen nesne kurulumunu veya metod kaydını bul; yalnızca sabit 475 metin aramasıyla sonuç çıkarma.
4. Çağrı hedefi `$f56560` olarak kanıtlanırsa, çağıranın `$p3` argüman dizisini oluşturan stack/store işlemlerini geriye izle.
5. İkinci Variant işaretçisi ve tür/payload alanları ancak aynı çağrı yolunda adres ve bellek içeriğiyle eşleştirilirse kesinleştirilsin.



## Otuz dokuzuncu aşama — slot 475'in element tablosu çevresinde yeniden doğrulanması

- İnceleme tarihi: 2026-12-11.
- Kaynaklar:
  - `index_wat_part_021.wat`, `(elem $e0 (i32.const 1)` segmenti.
  - `index_wat_part_019.wat`, tam dosya.
- Önceki aşamaların Base64 metni, 29-byte frame'i, `$f6705` STRING dönüşüm gövdesi ve `$f56629` giriş Variant'ları yeniden incelenmedi.

### 1. Element segmenti slot hesabının bağımsız doğrulaması

`$e0` element segmenti `i32.const 1` ile başladığı için ilk listedeki fonksiyon slot 1'e karşılık gelir. Segmentte 86.832 fonksiyon girdisi sayıldı. Sıfır tabanlı liste indeksi 474 olan, yani WASM table slot 475'teki öğe tekrar hesaplandı:

| Table slot | Element |
|---:|---|
| 470 | `$f391` |
| 471 | `$f390` |
| 472 | `$f390` |
| 473 | `$f55252` |
| 474 | `$f55180` |
| **475** | **`$f56560`** |
| 476 | `$f56705` |
| 477 | `$f56629` |
| 478 | `$f21895` |
| 479 | `$f55039` |
| 480 | `$f57024` |

`$f56560` element segmentinde tam olarak bir kez bulundu ve hesaplanan slot 475 ile eşleşti. Böylece önceki aşamadaki slot hesabı, segment başlangıcı ve tüm öğe sırası üzerinden bağımsız olarak doğrulandı.

### 2. Aynı tipteki dolaylı çağrı adaylarının yeniden sayımı

`index_wat_part_019.wat` tam içeriğinde `call_indirect $Uf (type $t6)` biçimindeki çağrılar yeniden sayıldı. Toplam **76** nokta bulundu. Bu sayı, 38. aşamadaki sayımla uyumludur.

Bu 76 noktanın tümü yalnızca `$t6` imzasını paylaşır. Herhangi birinin çalışma anında slot 475'i seçtiği sonucuna varılamaz. Özellikle `i32.load offset=48` ile alınan tablo indeksi, ilgili nesnenin runtime içeriği görülmeden 475 olarak kabul edilemez.

### 3. Bu aşamanın sonucu

**Kesinleşen:**
- `$e0` segmenti slot 1'den başlar.
- Slot 475'in girdisi `$f56560`'tır; element listesinde ikinci bir `$f56560` girdisi yoktur.
- Slot 475'in komşu kayıtları da yukarıdaki tabloda doğrulanmıştır.
- Parça 019'da `$t6` tipinde 76 adet `call_indirect` noktası vardır; önceki sayım teyit edilmiştir.

**Henüz kanıtlanmayan:**
- Bu 76 çağrı noktasından hangisinin runtime'da slot 475'i seçtiği.
- Slot indeksini taşıyan nesnenin hangi kurucu/başlatıcı tarafından oluşturulduğu.
- Gerçek gönderim anında çağrı noktasının nesne adresi ve offset 48 alanındaki sayısal değer.
- Gerçek gönderimde `$f56560.p3`, `$f56560.p4` ve ikinci Variant'ın runtime değerleri.

### 4. Bir sonraki dar hedef

Yeni bir genel `call_indirect` taraması yapılmayacak. Bir sonraki adım, tarama sonuçlarında tablo indeksinin nesneden `i32.load offset=48` ile alındığı çağrı noktalarından başlayıp, ilgili nesnenin offset 48 alanına hangi kurucu/atama yolunun değer yazdığını bulmaktır. Ancak bu statik aday, tarayıcı debugger'ında gerçek gönderim anındaki çağrı indeksi 475 olarak gözlenmeden hedef çağrı diye raporlanmayacaktır.

Runtime doğrulaması için gereken asgari veri hâlâ aynıdır: gerçek çağrı frame'inde `$f56560.p3`, `$f56560.p4`, `*(p3+4)), Variant tür kodu ve çağrı indeksinin 475 olup olmadığı. Bu değerler mevcut WAT dosyalarından türetilemez.
