# Amberlume sitesi: tasarım kararları

Kaynak uygulamanın kendisi ve mağaza görselleri: tek bir tespih, akşamdan gün doğumuna. Başka sitelerle karşılaştırma yapılmadı.

- **Zemin:** her bölüm bir üsttekinin bittiği renkte başlar: `#04130f`, `#0b4334`, `#0c3350`, `#0d2354`, `#23285f`, `#30295f`, `#3c2c62`, `#5c3a68`, kapanışta `#8e5262`, `#d98d5d`, `#e59a5c`. Metin sayfalarında `--deep` ile `--ground`.
- **Yazı rengi:** `--ink #fbf6ea`, ikincil yazı onun %80'i, kehribar `--amber #ffc067` (odak, seçili taş, "yakında"). Gün doğumunda koyu mor `#24102c`. En ışıklı noktada en düşük kontrast 4,7:1.
- **Yazı:** Manrope (bütün Latin metin), Amiri (yalnız Arapça). Başlıklar 600 kalınlıkta. Sayı, ardından gelen sözcükten ayrılmaz (`build.py` yapar).
- **Gökyüzü (`sky.js`):** uygulamadaki ışık dalgaları ve bir kutup noktasının çevresinde yavaşça dönen yıldızlar. Yazının, özellikle Arapçanın arkasına yıldız çizilmez (harfin noktası gibi durur). WebGL yoksa ya da kaybolursa düz renk geçişi görünür.
- **Halka (`ring.js`):** uygulamadaki halkanın aynısı: dikey oval, yaylı dönüş, sarkaç gibi sallanan püskül; taneler uygulamanın kendi çizim koduyla üretildi (`img/app`). 21'den başlar, mağazadaki ilk kare gibi.
- **İp (`rope.js`):** 99 cam tane, sayfanın boyu ne olursa olsun; mağaza görsellerinin motoruyla çizildi (`img/string`, sondaki imame `img/imame`). İlk telefonun ekranındaki ipin ucundan, aynı eğimle başlar (Emre, 2027-01-01; `END` ve `SLOPE`, ekran görüntüsü değişirse yeniden ölçülür). Telefonların arkasından geçer, köşe yapmaz. Hiçbir tane yazıya değmez. Yerleşim değişince `check-rope.js` ile ölçülür.
- **Hareket:** dokununca halka döner; kaydırdıkça taneler yanıp ipte kayar, imame hafifçe sallanır; gökyüzü çok yavaş akar. "Hareketi Azalt" açıksa hepsi durur, ipin taneleri baştan yanıktır.
- **Telefonlar:** uygulamanın gerçek ekranları, dik, tam karşıdan, her dilde kendi ekranı. Neyin Pro olduğu yalnız "Ücretsiz / Pro" bölümünde ve taş seçiminde yazar (Emre, 2027-01-01).
- **Şekil:** kart yalnız "Ücretsiz / Pro" bölümünde. Süs ve büyük harfli etiket yok.
- **Metin:** uzun tire yok, uygulamada olmayan özellik yazılmaz, fiyat yazılmaz. Başlık ve alt satırlar mağaza görselleriyle aynıdır.

## Çalıştırmak
- Metinler `content/` içindedir. Değiştirince `python3 build.py`, sonra `python3 check.py`.
- Yerelde bakmak: `python3 -m http.server 4173 --bind 127.0.0.1`, ardından `http://localhost:4173`.
- Uygulama yayına çıkınca `build.py` içindeki `STORE_URL` doldurulur: "Yakında" yazıları indirme düğmesine döner.
- Deponun adı değiştirilmez: uygulamanın içindeki eski gizlilik bağlantısı ona bağlıdır.
