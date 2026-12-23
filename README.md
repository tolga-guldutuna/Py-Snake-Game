# Crazy Python · Snake

Python Turtle ile oynanan masaüstü yılan oyunu. Yılan yemi yedikçe uzar ve hızlanır. Duvar veya gövde çarpışması mevcut puanı sıfırlar. Oturumun en yüksek puanı korunur.

## Çalıştırma

Python 3.10 veya üstü ve Tk desteği gerekir. Windows/macOS Python kurulumunda Tk desteğini seçin. Linux'ta dağıtımınızın Tkinter paketini kurun.

```bash
python yilan.py
```

Yön tuşlarıyla hareket edin. ESC pencereyi kapatır. Ekran açılmıyorsa `python -m tkinter` ile Tk desteğini kontrol edin.

## Yapı ve testler

- [Oyun kuralları](snake_game.py) Turtle'dan bağımsızdır.
- [Turtle arayüzü](yilan.py) klavye olaylarını ve çizimi yönetir.
- [Akış şeması](flowchart.PNG) ilk proje tasarımını gösterir.

```bash
python -m unittest -v
python -m compileall -q yilan.py snake_game.py
```

Birim testleri ilk hareketi, ters yöne dönme kuralını, yemi, puanı ve çarpışmaları kontrol eder. Grafik pencere testler sırasında açılmaz.
