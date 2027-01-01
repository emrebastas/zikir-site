# Amberlume sitesi: tasarım kararları

Kaynak uygulamanın kendisi ve mağaza görselleri: tek bir tespih, akşamdan gün doğumuna. Başka sitelerle karşılaştırma yapılmadı.

- **Zemin:** her bölüm bir üsttekinin bittiği renkte başlar: `#04130f`, `#0b4334`, `#0c3350`, `#0d2354`, `#23285f`, `#30295f`, `#3c2c62`, `#5c3a68`, kapanışta `#8e5262`, `#d98d5d`, `#e59a5c`. Metin sayfalarında `--deep` ile `--ground`.
- **Yazı rengi:** `--ink #fbf6ea`, ikincil yazı onun %80'i, kehribar `--amber #ffc067` (odak, seçili taş, "yakında"). Gün doğumunda koyu mor `#24102c`. En düşük kontrast 5,2:1.
- **Yazı:** Manrope (bütün Latin metin), Amiri (yalnız Arapça). Başlıklar 600 kalınlıkta. Sayı, ardından gelen sözcükten ayrılmaz (`build.py` yapar).
- **İp (`rope.js`):** 99 tane, sayfanın boyu ne olursa olsun. Taneler mağaza görsellerinin motoruyla çizildi (`img/beads`). Hiçbir tane yazıya ya da ekrandaki içeriğe değmez; yalnız yakın plan ve namaz telefonunun alt kenarının önünden geçer. Ayetin önüne hiçbir şey gelmez. Yerleşim değişince `check-rope.js` ile ölçülür.
- **Hareket:** kaydırdıkça taneler yanar, dokununca halka sayar. Başka hareket yok. "Hareketi Azalt" açıksa ipin hepsi yanıktır.
- **Telefonlar:** uygulamanın gerçek ekranları, dik, tam karşıdan, her dilde kendi ekranı. Pro olan özelliğin altında bunu söyleyen satır durur.
- **Şekil:** kart, süs ve büyük harfli etiket yok.
- **Metin:** uzun tire yok, uygulamada olmayan özellik yazılmaz, fiyat yazılmaz. Başlık, alt satır ve Pro satırları mağaza görselleriyle aynıdır.

## Çalıştırmak
- Metinler `content/` içindedir. Değiştirince `python3 build.py`, sonra `python3 check.py`.
- Yerelde bakmak: `python3 -m http.server 4173 --bind 127.0.0.1`, ardından `http://localhost:4173`.
- Uygulama yayına çıkınca `build.py` içindeki `STORE_URL` doldurulur: "Yakında" yazıları indirme düğmesine döner.
- Deponun adı değiştirilmez: uygulamanın içindeki eski gizlilik bağlantısı ona bağlıdır.
