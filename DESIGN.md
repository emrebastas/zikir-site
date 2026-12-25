# Amberlume sitesi: tasarım kararları

Kaynak uygulamanın kendisi: gece zümrüdü zemin, kehribar taneler, imame ve püskül. Başka sitelerle karşılaştırma yapılmadı.

- **Renk:** zemin `--ground #06201a`, derin zemin `--deep #04130f`, yazı `--ink #fbf6ea`, ikincil yazı `--muted #a9bdb3`, kehribar `--amber #ffc067` (bağlantı altı, odak, sayılan tane), sayılmamış tane `--bead #5b3a22`, çizgi `--line`.
- **Yazı:** Manrope (bütün Latin metin), Amiri (yalnız Arapça). Gövde 17 px / 1.6, satır en çok 68 karakter. Başlıklar 600 kalınlıkta.
- **Boşluk:** 8'in katları; kenar `--gutter`.
- **Şekil:** kart, gölge ve kutu yok. Tek süs tespih halkası, tek etkileşim ona dokunup saymak.
- **Hareket:** yalnız dokununca. Hareketi azalt açıksa geçiş yok.
- **Metin:** uzun tire yok, büyük harfli etiket yok, uygulamada olmayan özellik yazılmaz.

Metinler `build.py` içindedir. Değiştirince `python3 build.py` çalıştır. Adres değişirse yalnız `SITE` ve `BASE` değişir.
