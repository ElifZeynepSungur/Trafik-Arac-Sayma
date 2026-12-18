<div align="center">

# 🚗 Trafik Araç Sayma

**YOLOv8 ile videodaki araçları tespit eden, her aracı kimlik numarasıyla takip eden ve sanal bir çizgiyi geçenleri sayan Python projesi**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-111F68)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)

<img src="docs/sayim.gif" width="640" alt="Videoda araçların etrafında mavi kutular ve kimlik numaraları; sarı sayma çizgisini geçen araçlarla sol üstteki SAYILAN değeri artıyor">

</div>

## Ne yapıyor?

- Videodaki **otomobil, motosiklet, otobüs ve kamyonları** YOLOv8 ile tespit eder.
- Her araca bir **kimlik numarası** verir ve onu kareden kareye takip eder.
- Aracın merkez noktası sarı **sayma çizgisine** geldiğinde aracı sayar; aynı araç ikinci kez sayılmaz.
- Kutuları, kimlik numaralarını, merkez noktalarını ve toplam sayıyı görüntünün üstüne çizer.

## Nasıl çalışır?

```text
video karesi ──▶ 1024×768'e küçült ──▶ YOLOv8n ile tespit + takip ──▶ merkez çizgiye yakın mı? ──▶ sayaç
                                        (yalnızca araç sınıfları)        (± 20 piksel)              (her kimlik bir kez)
```

1. Her kare 1024×768 boyutuna getirilir.
2. `model.track(...)` hem araçları bulur hem de onları kareler arasında eşleştirir (Ultralytics'in yerleşik takipçisi). Yalnızca COCO veri setinin araç sınıfları kullanılır: `2` otomobil, `3` motosiklet, `5` otobüs, `7` kamyon. Güven eşiği `0.3`'tür.
3. Her kutunun merkez noktası hesaplanır. Merkez, `y = 345` çizgisinin ±20 piksel yakınındaysa ve bu kimlik daha önce sayılmadıysa sayaç bir artar.
4. Sonuç bir pencerede canlı gösterilir; `q` tuşu programı kapatır.

## Kurulum

```bash
git clone https://github.com/ElifZeynepSungur/Trafik-Arac-Sayma.git
cd Trafik-Arac-Sayma
python -m venv .venv
.venv\Scripts\activate            # macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt

python main.py
```

Model dosyası (`yolov8n.pt`) ve örnek video (`trafik.mp4`, yaklaşık 100 MB) depoda olduğu için ayrıca bir şey indirmeye gerek yoktur; bu yüzden depoyu indirmek biraz sürebilir.

## Ayarlar

[`main.py`](main.py) içindeki değerler:

| Değer | Varsayılan | Açıklama |
|---|---|---|
| `cv2.VideoCapture("trafik.mp4")` | `trafik.mp4` | Sayılacak video; `0` yazılırsa web kamerası kullanılır |
| `cizgi_y` | `345` | Sayma çizgisinin yüksekliği (1024×768 karede) |
| `tolerans` | `20` | Merkezin çizgiye ne kadar yakınken sayılacağı (piksel) |
| `conf` | `0.3` | Tespit için en düşük güven değeri |
| `classes` | `[2, 3, 5, 7]` | Sayılacak COCO sınıfları |

Başka bir videoda çizginin yerini o görüntüye göre ayarlamak gerekir.

## Proje yapısı

```text
main.py       Tespit, takip, sayma ve görüntüleme
yolov8n.pt    YOLOv8 nano modeli (COCO üzerinde eğitilmiş)
trafik.mp4    Örnek trafik videosu
```

## Sınırlamalar

- Sayım yön ayırt etmez; çizgiyi iki yönde geçen araçlar da sayılır.
- Takipçi bir aracın kimliğini kaybedip yeni kimlik verirse araç iki kez sayılabilir. Birbirini kapatan araçlar ise hiç sayılmayabilir.
- İşlem işlemcide yapıldığında gerçek zamandan yavaş olabilir; NVIDIA ekran kartı varsa PyTorch'un CUDA sürümüyle çok daha hızlı çalışır.
