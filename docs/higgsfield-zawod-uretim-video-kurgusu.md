# Ak Bulut Zawod üretim videosu — kurgu v1

## Amaç

Mevcut 10 saniyelik Blender dış görünüş videosunu görsel başlangıç kabul ederek,
kamerayı yeni fabrikanın dışından üretime taşıyan yaklaşık 30 saniyelik bir film.
Anlatı: **ham alçı taşı → öğütme ve kalsinasyon → alçı levha üretimi ve kurutma →
istifleme ve sevkiyat**. İlk film tek bir ana ürün hattını izler; tavan paneli ve
kuru karışım hatları ayrı bölüm olarak ele alınabilir.

Bu, mevcut projenin üretim sırasını anlatan temsili bir görselleştirmedir.
Makine yerleşimi, kapasite ve ölçüler gerçek tesiste doğrulanmış değerler gibi
sunulmaz. Başlangıç referansı:
`/Users/dadebay/Downloads/AkBulut-Zawod-Dis-Gorunus-10s-Blender.mp4`.
Üretim sırası ve makineler için `docs/interior-process-layout.md`,
`public/models/cad-interiors.glb` ve `public/equipment/` kullanılır.

## Dört kliplik akış

| Klip | Film zamanı | Görüntü ve kamera | Anlatılan işlem | Bağlantı |
| --- | --- | --- | --- | --- |
| 1. Tesis | 0–6 sn | Mevcut videodaki geniş hava açısı. Kamera beyaz yeni üretim salonuna doğru alçalır; yeşil çatılı komşu binalar, ağaç bantları ve mavi havuz aynı konumda kalır. Son karede üretim girişinin karanlık açıklığı kadrajı doldurur. | Fabrikanın ölçeği ve ham madde giriş noktası. | Karanlık kapı açıklığında kesme. |
| 2. Ham madde | 6–13 sn | Kapı içinden başlayan alçak, yavaş kamera hareketi. Alçı taşı kabul bunkeri, kapalı kırıcı/öğütme hattı, çelik silolar ve proses kulesi. Kısa yakın planlarda malzemenin doğru yönde ilerlediği görülür. | Taşın hazırlanması ve kalsinasyon; kuru alçı elde edilmesi. | Son karede kapalı boru/transfer hattı; sonraki klipte mikser beslemesi. |
| 3. Levha hattı | 13–22 sn | Geniş ve aydınlık üretim holünde hat boyunca yanal takip. Kalsine alçı mikserde suyla birleşir, iki kâğıt tabakası arasına yayılır; levha bant üzerinde şekillenir, kesilir ve kurutucuya girer. | Islak levhanın oluşması, kesilmesi ve kurutulması. | Kurutucu çıkışındaki tamamlanmış levhaya hareket eşleştirmesi. |
| 4. Nihai ürün | 22–30 sn | Kurutulmuş levhalar açık rulolu hatta çıkar. İki robot kol levhaları palete dizer; son planda forklift veya TIR yükleme alanına yönelir. Kamera paletlerden hafifçe yükselerek salonu gösterir. | İstifleme, paketleme ve sevkiyat. | Logo ve kapanış yazısı son kurguda eklenir. |

## Görsel yön

- **Biçim:** 16:9 yatay; mevcut 1920×1080 referansa uyumlu. Higgsfield web
  arayüzündeki Seedance 2.5 Unlimited, 720p ve High bitrate seçeneğiyle
  üretim. 9:16 ekran görüntüsündeki seçim bu film için 16:9 yapılır.
- **Görünüş:** Gün ışığı, doğal gölgeler, endüstriyel beyaz/gri metal,
  gerçekçi beton ve hafif atmosferik toz. Gösterişli bilimkurgu ışıkları yok.
- **Süreklilik:** Her klibin son karesi bir sonrakinin ilk kare referansı.
  Girişte kesme kapı karanlığında saklanır. Aynı çatı kirişi, makine rengi,
  zemin çizgisi ve ışık yönü sonraki klipte korunur.
- **Dış yerleşim kontrolü:** İlk hava çekiminde üç ayrı demiryolu görünür:
  solda ana caddeyi kesen dış hat; eski yeşil çatılı kampüs ile yeni beyaz
  fabrika arasındaki orta hat; beyaz fabrikanın sağ dış sınırındaki hat.
  Soldaki cadde kadrajın arka tarafında bozkıra doğru kesintisiz devam eder.
  Raylar birbirine birleştirilmez, havuzdan veya otoparktan geçirilmez.
  Eski ve yeni fabrika arasındaki hat, önde mevcut sol hattın üstünden ayrı
  bir noktadan kadraja girer. Dağ sırtı yalnız fabrikanın arkasındaki sağ
  ufukta başlar; tesis alanına taşmaz.
- **Doğruluk:** Önce kalsinasyon, sonra suyla karıştırma; levha kesildikten
  sonra kurutulur. Kurutucu ikinci bir kalsinasyon işlemi gibi gösterilmez.
  Kırıcı ve kapalı boruların içindeki malzeme dışarıda uçuşmaz.
- **Yazı/logo:** Üretim modelinden metin isteme. Gerçek Ak Bulut logosu ve
  Türkmençe aşama adları son montajda keskin vektör/görsel olarak eklenir.
  Yapay modelin okunaksız tabela veya rastgele marka üretmesi kabul edilmez.
- **Ses:** Ortam ve makine sesleri ayrı dengelenir. İstenirse kısa Türkmençe
  anlatım son montajda eklenir; makine sesleri konuşmanın altında kalır.

## Animasyonla açıklama

Sinematik görüntü süreci tek başına anlatmaz. Son montajda fiziksel makine
hareketlerinin üzerine kısa, temiz hareketli açıklamalar eklenir:

| Zaman | Hareketli açıklama | İzleyicinin anlaması gereken |
| --- | --- | --- |
| 0–6 sn | Tesisin ilgili bina ve girişine ince bir iz çizgisi yaklaşır. | Hikâye yeni üretim tesisinde başlıyor. |
| 6–13 sn | `Ham madde → öğütme → kalsinasyon` aşamaları sırayla belirir; küçük bir akış çizgisi yalnızca gerçek kapalı hatların üstüne oturur. | Alçı taşı, levha üretimine uygun kuru malzemeye dönüşür. |
| 13–22 sn | `Su + alçı → levha → kesim → kurutma` işaretleri levhayla aynı yönde ilerler. Levhanın şekli ve rengi işlemler arasında tutarlı kalır. | Süreç sırası ve kurutucunun rolü anlaşılır. |
| 22–30 sn | Robotun aldığı levha üzerinde kısa vurgu; palet sayacı yalnızca görünür istiflemeyle ilerler. `Hazır ürün → sevkiyat` kapanışı. | Üretim tamamlanıp ürün sevke hazırlanır. |

Bu açıklamalar video modelinin içine yazdırılmaz; net Türkçe/Türkmençe metin,
ok ve işaretler montajda eklenir. Makinenin içini göstermek için kaynakta
olmayan mekanizma uydurulmaz; gerekirse mevcut 3D modelden ayrı kesit alınır.

### Kısa anlatıcı metni taslağı (Türkçe)

> Ham alçı taşı tesise alınır, öğütülür ve ısıl işlemle hazırlanır. Elde edilen
> alçı, suyla karıştırılıp iki kâğıt katmanı arasında levhaya dönüşür. Levhalar
> şekillendirilir, kesilir ve kurutulur. Son aşamada robotlar ürünleri istifler;
> paletler sevkiyata hazırlanır.

Anlatımın son dili ve terminolojisi, üretim tesisinin onayladığı ifadelerle
Türkmençe olarak kaydedilir.

## Üretim yöntemi

1. Blender videosundan dış görünüş referans karesi çıkarılır. İçerideki üç
   sahne için mevcut Three.js/CAD modelinden kamera açısı ve makine referansları
   hazırlanır. `public/equipment/` içindeki resimler temsilidir; tesise ait
   doğrulanmış fotoğraf diye gösterilmez.
2. Higgsfield **web sitesinde** her klip ayrı üretilir. Her seferinde
   `Unlimited mode` açık ve `Generate Unlimited` görünür olmalıdır. MCP/CLI
   üretimi bu ücretsiz moda girmez ve kredi tüketir.
3. Her çıktıda mimari tutarlılık, makine sayısı, nesne kaybolması, malzeme
   akış yönü ve son kare kontrol edilir. Gerekirse yalnız sorunlu klip yenilenir.
4. Dört klip montajda ritme göre kısaltılır; eşleşen karelerde sert kesme veya
   kısa ses köprüsü kullanılır. Aşama adları, logo ve final ses miksajı eklenir.

## Karar noktası

Bu kurgu **alçı levha üretimini** ana hikâye seçer. Fabrikanın tavan paneli,
kuru karışım ve eski kampüs hatlarını da aynı filmde ayrıntılı anlatmak için
30 saniye yetersiz kalır; onlar devam filmi veya daha uzun bir sürüm olur.
