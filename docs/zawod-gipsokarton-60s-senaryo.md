# Zawod gipsokarton filmi — 60 saniyelik senaryo

## Kapsam

Bir malzeme akışı izlenir: ham alçı taşı → kırma/depolama → öğütme ve kalsinasyon → suyla karıştırma → kâğıtlar arasında levha oluşturma → sertleşme ve kesme → kurutma → istifleme, sarma ve sevkiyat. Bu çekim, mevcut Three.js tesis yerleşimine dayalı temsili bir anlatımdır; makine kapasiteleri ve kesit içindeki doğrulanmamış ayrıntılar gerçek tesis verisi olarak sunulmaz.

| Zaman | Görüntü ve kamera | Gösterilen çalışma | Son kare bağlantısı |
| --- | --- | --- | --- |
| 0–10 sn | Düzeltilmiş dış görünüş görseliyle aynı hava açısı. 0–3 sn tüm yerleşim ve raylar; 3–7 sn beyaz yeni fabrikaya yavaş yaklaşma; 7–10 sn ham madde kabul kapısına alçalma. | Tesisin ölçeği, ham madde stok sahası ve alçının giriş noktası. Dağ yok; son onaylanan yol/ray düzeni ve küçük ağaçlar korunur. | Kapı karanlığında kesme. |
| 10–20 sn | Aynı yönde içeri giren kamera: stok sahası → kabul bunkeri → kırıcı → kapalı konveyör ve silo. | Kepçe taşları bunkere bırakır. Kırıcının kısa 3D kesitinde hareketli çene taş parçalarını küçültür. Malzeme kapalı taşıma hattından siloya ilerler. | Silo çıkışındaki toz beslemesini takip eden kesme. |
| 20–30 sn | Silo ve proses kulesi; dış çekimden kontrollü 3D kesite geçiş. | Öğütme/sınıflandırma; tartım ve ısıl işlem. Döner termal makine kesitinde ısı girişi, alçının kalsine ürüne dönüşmesi; egzoz ve filtre hattı ürün hattından ayrı gösterilir. Soğutulan ürün kapalı transferden mikser tarafına gider. | Kuru alçının mikser besleme ağzına yakın plan. |
| 30–40 sn | Mikserden oluşum hattına tek yönde yanal takip. | Kalsine alçı, ölçülü su ve katkılar mikserde karışır. Alttan gelen kâğıda bulamaç yayılır; üst kâğıt kapanır ve form verme başlığı levha kalınlığını oluşturur. Tek bir levha şeridi bant üzerinde ilerler. | Aynı levha şeridi sertleşme bandına girer. |
| 40–50 sn | Bant, kesici ve çok katlı kurutucu boyunca malzemeyi izleyen kamera. | Levha bant üzerinde sertleşir; hareketli kesici boyuna göre ayırır. Kurutucu kesitinde sıcak hava fazla serbest suyu uzaklaştırır; ikinci kalsinasyon gibi gösterilmez. Kuru levha çıkışta kontrol edilir. | Kurutucudan çıkan levha rulolu kabul hattına ulaşır. |
| 50–60 sn | Rulolu hat → levha istifleme platformu → sarma istasyonu → stok/sevkiyat. | Levha destekli istif platformunda palete alınır, paket sarılır, forklift hazır paleti stok alanına taşır. Son planda tesis ve ürün birlikte görünür. | Logo ve kısa kapanış metni montajda eklenir. |

## Makinenin içini gösterme dili

- Önce makinenin dış gövdesi ve gerçek konumu gösterilir. Ardından gövdenin yalnız ilgili bölümü kısa süreli saydamlaşır veya kesit açılır; kamera iç parçaların ve malzemenin yönünü görür. Sonra tekrar dış görünüme dönülür.
- Kırıcıda hareketli çene ve taş; değirmende öğütme; termal makinede ısı ve buhar/egzozun ayrı yolu; mikserde kuru besleme, su ve karıştırıcı; form başlığında alt kâğıt/bulamaç/üst kâğıt; kurutucuda levha ve hava akışı gösterilir.
- Akış okları, kesit sınırları ve kısa Türkçe/Türkmençe etiketler son montajda eklenir. Bilinmeyen iç mekanizma gerçek cihazın kesin çizimi gibi sunulmaz; gerektiğinde “şematik kesit” etiketi kullanılır.
- Dış çekim ve bina içi geniş planlar fotogerçekçi olabilir; makine kesitleri mevcut Three.js/CAD geometriye bağlı Blender veya Three.js animasyonuyla hazırlanır. Yapay video üretimi kesit içindeki dişli, boru ve malzeme bağlantısını serbestçe uydurmamalıdır.
- Her klibin son görünen nesnesi sonraki klibin ilk nesnesi olur; taş → toz → kuru alçı → bulamaç → ıslak levha → kuru levha → palet renk ve biçim değişimi tutarlı ilerler.

## Dayanak ve sınırlama

- Tesis yerleşimi ve mevcut bağlantılar: `src/industrial/processPlan.js`, `src/industrial/interiorEquipment.js`, `src/industrial/boardLineHall.js`, `src/industrial/boardPalletizer.js`.
- Genel üretim sırası: Gypsum Association, “Making Gypsum Board”; Knauf, “Plasterboard Production”. Bunlar fabrika özelindeki ekipman modelini veya çalışma parametrelerini doğrulamaz.
- İlk kare referansı: `docs/video-references/01-exterior-rail-terminal-corrected.png`.
