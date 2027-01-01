"""Shared labels and the privacy, terms and support pages in the four languages."""
MAIL = '<a href="mailto:hi@emrebastas.com">hi@emrebastas.com</a>'
EULA = 'https://www.apple.com/legal/internet-services/itunes/dev/stdeula/'
REFUND = 'https://reportaproblem.apple.com'
APPLE = 'https://www.apple.com/legal/privacy/'
GITHUB = 'https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement'

UI = {
    'en': dict(base='/', skip='Skip to content', lang='Language', privacy='Privacy', terms='Terms', support='Support',
               foot='Made by Emre Baştaş, 2027', nav='Footer', lost='This page doesn’t exist', back='Go to the home page'),
    'tr': dict(base='/tr/', skip='İçeriğe geç', lang='Dil', privacy='Gizlilik', terms='Koşullar', support='Destek',
               foot='Yapan: Emre Baştaş, 2027', nav='Alt menü', lost='Böyle bir sayfa yok', back='Ana sayfaya git'),
    'fr': dict(base='/fr/', skip='Aller au contenu', lang='Langue', privacy='Confidentialité', terms='Conditions', support='Assistance',
               foot='Créé par Emre Baştaş, 2027', nav='Pied de page', lost='Cette page n’existe pas', back='Aller à la page d’accueil'),
    'id': dict(base='/id/', skip='Langsung ke konten', lang='Bahasa', privacy='Privasi', terms='Ketentuan', support='Bantuan',
               foot='Dibuat oleh Emre Baştaş, 2027', nav='Footer', lost='Halaman ini tidak ada', back='Buka halaman utama'),
}

TEXT = {
    'privacy': {
        'en': ('Privacy policy', 'Amberlume collects no personal data. What the app keeps on your device and what Apple handles.', 'Last updated: 1 January 2027', f'''
<p class="summary">Amberlume does not collect any personal data. There is no account, no advertising, no analytics and no tracking. Your app data stays on your device and, if enabled, in your own iCloud account. We never receive it.</p>
<h2>What stays on your device</h2>
<ul>
<li>Your counts, history, streak and the dhikrs you add.</li>
<li>Your city, prayer time settings and reminders.</li>
<li>Your other choices in the app, and whether you have Pro.</li>
</ul>
<p>We do not receive any of this. Deleting the app also deletes it from that device. If you back up your whole device to iCloud or a computer, Apple may include app data in that backup.</p>
<h2>iCloud backup</h2>
<p>If iCloud is enabled on your iPhone, Amberlume automatically backs up your counts, history, the dhikrs you added, your reminders, the city you selected from the list and your settings to your own iCloud account. This lets you restore your data after reinstalling the app or switching phones. The backup also saves your device model so you know which backup to restore. This backup does not sync between devices, and Pro information is not included. Apple stores the backup, and we cannot access or read it.</p>
<p>Deleting the app does not delete the backup in iCloud. To delete the backup or turn off iCloud for Amberlume, open Settings on your iPhone, tap your name, and then tap iCloud.</p>
<h2>Location</h2>
<p>You can choose your city from a list, without sharing your location. If you tap “Use my location” instead, the app asks for permission and reads your location once. It rounds it to about one kilometer and keeps that on your device, because prayer times are calculated from it every day. It is never sent to us or anyone else, and it is not included in Amberlume’s iCloud backup.</p>
<p>To replace the saved location, choose a city from the list. You can take the permission back in the Settings app of your device.</p>
<h2>Reminders</h2>
<p>If you turn on a reminder, the app asks for permission to send notifications. Your device schedules them itself. Nothing goes through a server.</p>
<h2>Buying Pro</h2>
<p>Apple handles the payment. The app never sees your card or your payment details. It only learns from Apple which plan you have and when it ends, and keeps that on your device.</p>
<p>Apple gives developers sales reports. If you have chosen in your device settings to share analytics with app developers, Apple may also send us crash and usage reports. We cannot tell who you are from these. See <a href="{APPLE}">Apple’s privacy policy</a>.</p>
<h2>Siri and the Action Button</h2>
<p>If you use Amberlume with Siri, Apple processes your request. The app only receives the command, such as counting one.</p>
<h2>Writing to us</h2>
<p>If you email us, we use your address and message only to answer you. We delete them when they are no longer needed, or sooner if you ask.</p>
<h2>Children</h2>
<p>Amberlume does not collect personal data from anyone, including children.</p>
<h2>This website</h2>
<p>This site sets no cookies and has no analytics. The count on the home page is not saved. The site is hosted on GitHub Pages, and GitHub may log visitors’ IP addresses for security. See <a href="{GITHUB}">GitHub’s privacy statement</a>.</p>
<h2>Contact and your rights</h2>
<p>Amberlume is made by Emre Baştaş, an independent developer in Türkiye, who is the data controller for the emails you send. You can ask to see, correct or delete them. Your rights under Article 11 of Türkiye’s data protection law (KVKK) are reserved, and you can also complain to the data protection authority in your country. Write to {MAIL}.</p>
<p>If this policy changes, the new version and its date appear on this page.</p>'''),
        'tr': ('Gizlilik politikası', 'Amberlume kişisel veri toplamaz. Uygulama cihazında neleri saklar, Apple neleri yürütür.', 'Son güncelleme: 1 Ocak 2027', f'''
<p class="summary">Amberlume hiçbir kişisel veri toplamaz. Hesap, reklam, analitik ve takip yok. Uygulamadaki verilerin cihazında ve açıksa kendi iCloud hesabında kalır, bize ulaşmaz.</p>
<h2>Cihazında kalanlar</h2>
<ul>
<li>Sayıların, geçmişin, kaç gündür aralıksız devam ettiğin ve eklediğin zikirler.</li>
<li>Şehrin, namaz vakti ayarların ve hatırlatmaların.</li>
<li>Uygulamadaki öbür seçimlerin ve Pro’nun açık olup olmadığı.</li>
</ul>
<p>Bunların hiçbiri bize ulaşmaz. Uygulamayı silersen o cihazdan da silinir. Bütün cihazını iCloud’a ya da bilgisayara yedekliyorsan Apple, uygulama verisini o yedeğe de ekleyebilir.</p>
<h2>iCloud yedeği</h2>
<p>iPhone’unda iCloud açıksa Amberlume; sayılarını, geçmişini, eklediğin zikirleri, hatırlatmalarını, listeden seçtiğin şehri ve ayarlarını senin iCloud hesabına kendiliğinden yedekler. Böylece uygulamayı yeniden kurduğunda ya da telefon değiştirdiğinde verilerini geri yükleyebilirsin. Hangi yedeği geri yüklediğini görebilmen için cihazının modeli de yedeğe eklenir. Bu yedek telefonlar arasında eşitleme yapmaz, Pro bilgisi de yedeğe girmez. Yedeği Apple saklar, biz erişemeyiz ve okuyamayız.</p>
<p>Uygulamayı silmek iCloud’daki yedeği silmez. iPhone’unda Ayarlar’ı açıp adına, ardından iCloud’a dokunarak yedeği silebilir ya da Amberlume için iCloud’u kapatabilirsin.</p>
<h2>Konum</h2>
<p>Konumunu paylaşmadan şehrini listeden seçebilirsin. Bunun yerine “Konumumu kullan”a dokunursan uygulama izin ister ve konumunu bir kez okur. Yaklaşık bir kilometreye yuvarlayıp cihazında saklar, çünkü vakitler her gün buna göre hesaplanır. Ne bize ne de başka birine gönderilir, Amberlume’un iCloud yedeğine de girmez.</p>
<p>Saklanan konumu değiştirmek için listeden bir şehir seç. İzni cihazının Ayarlar uygulamasından geri alabilirsin.</p>
<h2>Hatırlatmalar</h2>
<p>Bir hatırlatma açarsan uygulama bildirim izni ister. Bildirimi cihazın kendisi kurar, hiçbir şey sunucudan geçmez.</p>
<h2>Pro satın almak</h2>
<p>Ödemeyi Apple alır. Uygulama kartını ve ödeme bilgilerini hiç görmez. Apple’dan yalnız hangi plana sahip olduğunu ve ne zaman bittiğini öğrenir, bunu da cihazında saklar.</p>
<p>Apple geliştiricilere satış raporları verir. Cihazının ayarlarında analizleri uygulama geliştiricileriyle paylaşmayı açtıysan Apple bize çökme ve kullanım raporları da iletebilir. Bunlardan kim olduğunu anlayamayız. Ayrıntılar: <a href="{APPLE}">Apple gizlilik politikası</a>.</p>
<h2>Siri ve Eylem düğmesi</h2>
<p>Amberlume uygulamasını Siri ile kullanırsan isteğini Apple işler. Uygulamaya yalnız komut gelir, örneğin “bir tane say”.</p>
<h2>Bize yazmak</h2>
<p>E-posta gönderirsen adresini ve mesajını yalnız sana cevap vermek için kullanırız. Gerek kalmayınca sileriz, istersen daha önce de sileriz.</p>
<h2>Çocuklar</h2>
<p>Amberlume, çocuklar dahil hiç kimseden kişisel veri toplamaz.</p>
<h2>Bu site</h2>
<p>Sitede çerez ve ziyaretçi ölçümü yok. Ana sayfadaki sayı kaydedilmez. Site GitHub Pages’te barındırılır, GitHub güvenlik için ziyaretçilerin IP adresini kaydedebilir. Ayrıntılar: <a href="{GITHUB}">GitHub gizlilik bildirimi</a>.</p>
<h2>İletişim ve hakların</h2>
<p>Amberlume uygulamasını Türkiye’deki bağımsız geliştirici Emre Baştaş yapıyor. Gönderdiğin e-postalar için veri sorumlusu da odur. Bunları görmek, düzeltmek ya da sildirmek isteyebilirsin. KVKK’nın 11. maddesindeki hakların saklıdır, Kişisel Verileri Koruma Kurumu’na ya da ülkendeki veri koruma kurumuna şikâyette de bulunabilirsin. Adres: {MAIL}.</p>
<p>Bu metin değişirse yeni hâli ve tarihi bu sayfada yer alır.</p>'''),
        'fr': ('Politique de confidentialité', 'Amberlume ne collecte aucune donnée personnelle. Ce que l’app garde sur ton appareil et ce dont Apple s’occupe.', 'Dernière mise à jour : 1er janvier 2027', f'''
<p class="summary">Amberlume ne collecte aucune donnée personnelle. Il n’y a ni compte, ni publicité, ni mesure d’audience, ni suivi. Les données de l’app restent sur ton appareil et, si iCloud est activé, sur ton propre compte iCloud. Nous ne les recevons jamais.</p>
<h2>Ce qui reste sur ton appareil</h2>
<ul>
<li>Tes décomptes, ton historique, ta série de jours et les dhikrs que tu ajoutes.</li>
<li>Ta ville, tes réglages d’horaires de prière et tes rappels.</li>
<li>Tes autres choix dans l’app, et le fait d’avoir Pro ou non.</li>
</ul>
<p>Nous ne recevons rien de tout cela. Supprimer l’app efface aussi ces données de cet appareil. Si tu sauvegardes tout ton appareil sur iCloud ou sur un ordinateur, Apple peut inclure les données de l’app dans cette sauvegarde.</p>
<h2>Sauvegarde iCloud</h2>
<p>Si iCloud est activé sur ton iPhone, Amberlume sauvegarde automatiquement tes décomptes, ton historique, les dhikrs que tu as ajoutés, tes rappels, la ville choisie dans la liste et tes réglages sur ton propre compte iCloud. Tu peux ainsi restaurer tes données après avoir réinstallé l’app ou changé de téléphone. La sauvegarde contient aussi le modèle de ton appareil, pour que tu saches laquelle restaurer. Elle ne synchronise pas tes données entre appareils et ne contient pas les informations sur Pro. Apple conserve la sauvegarde ; nous ne pouvons ni y accéder ni la lire.</p>
<p>Supprimer l’app ne supprime pas la sauvegarde dans iCloud. Pour la supprimer ou désactiver iCloud pour Amberlume, ouvre Réglages sur ton iPhone, touche ton nom, puis iCloud.</p>
<h2>Position</h2>
<p>Tu peux choisir ta ville dans une liste, sans partager ta position. Si tu touches « Utiliser ma position », l’app demande l’autorisation et lit ta position une seule fois. Elle l’arrondit à environ un kilomètre et la garde sur ton appareil, car les horaires de prière sont calculés chaque jour à partir de cette position. Elle n’est jamais envoyée, ni à nous ni à qui que ce soit d’autre, et ne figure pas dans la sauvegarde iCloud d’Amberlume.</p>
<p>Pour remplacer la position enregistrée, choisis une ville dans la liste. Tu peux retirer l’autorisation dans l’app Réglages de ton appareil.</p>
<h2>Rappels</h2>
<p>Si tu actives un rappel, l’app demande l’autorisation d’envoyer des notifications. C’est ton appareil qui les programme. Rien ne passe par un serveur.</p>
<h2>Acheter Pro</h2>
<p>Apple se charge du paiement. L’app ne voit jamais ta carte ni tes informations de paiement. Apple lui indique seulement quelle formule tu as et quand elle se termine, et l’app garde cela sur ton appareil.</p>
<p>Apple fournit aux développeurs des rapports de vente. Si tu as choisi, dans les réglages de ton appareil, de partager les données d’analyse avec les développeurs, Apple peut aussi nous envoyer des rapports de plantage et d’utilisation. Ils ne nous permettent pas de savoir qui tu es. Voir la <a href="{APPLE}">politique de confidentialité d’Apple</a>.</p>
<h2>Siri et le bouton Action</h2>
<p>Si tu utilises Amberlume avec Siri, Apple traite ta demande. L’app reçoit seulement la commande, par exemple compter une fois.</p>
<h2>Nous écrire</h2>
<p>Si tu nous écris un e-mail, nous utilisons ton adresse et ton message uniquement pour te répondre. Nous les supprimons dès qu’ils ne sont plus nécessaires, ou plus tôt si tu le demandes.</p>
<h2>Enfants</h2>
<p>Amberlume ne collecte aucune donnée personnelle auprès de qui que ce soit, pas même des enfants.</p>
<h2>Ce site</h2>
<p>Ce site n’utilise ni cookies ni mesure d’audience. Le décompte de la page d’accueil n’est pas enregistré. Le site est hébergé sur GitHub Pages, et GitHub peut enregistrer l’adresse IP des visiteurs pour des raisons de sécurité. Voir la <a href="{GITHUB}">déclaration de confidentialité de GitHub</a>.</p>
<h2>Contact et tes droits</h2>
<p>Amberlume est développée par Emre Baştaş, développeur indépendant en Turquie, qui est responsable du traitement des e-mails que tu envoies. Tu peux demander à les consulter, à les faire corriger ou à les faire supprimer. Tes droits prévus à l’article 11 de la loi turque sur la protection des données (KVKK) sont préservés, et tu peux aussi déposer une plainte auprès de l’autorité de protection des données de ton pays. Écris à {MAIL}.</p>
<p>Si cette politique change, la nouvelle version et sa date seront publiées sur cette page.</p>'''),
        'id': ('Kebijakan privasi', 'Amberlume tidak mengumpulkan data pribadi. Apa yang disimpan aplikasi di perangkatmu dan apa yang ditangani Apple.', 'Terakhir diperbarui: 1 Januari 2027', f'''
<p class="summary">Amberlume tidak mengumpulkan data pribadi apa pun. Tidak ada akun, iklan, analitik, atau pelacakan. Data aplikasimu tetap berada di perangkatmu dan, jika iCloud aktif, di akun iCloud milikmu sendiri. Kami tidak pernah menerimanya.</p>
<h2>Yang tersimpan di perangkatmu</h2>
<ul>
<li>Hitungan, riwayat, hari beruntun, dan zikir yang kamu tambahkan.</li>
<li>Kota, pengaturan waktu salat, dan pengingatmu.</li>
<li>Pilihanmu yang lain di aplikasi, dan apakah kamu memiliki Pro.</li>
</ul>
<p>Kami tidak menerima satu pun dari data ini. Menghapus aplikasi juga menghapus data tersebut dari perangkat itu. Jika kamu mencadangkan seluruh perangkatmu ke iCloud atau komputer, Apple dapat menyertakan data aplikasi dalam cadangan itu.</p>
<h2>Cadangan iCloud</h2>
<p>Jika iCloud aktif di iPhone-mu, Amberlume otomatis mencadangkan hitungan, riwayat, zikir yang kamu tambahkan, pengingat, kota yang kamu pilih dari daftar, dan pengaturanmu ke akun iCloud milikmu sendiri. Dengan begitu, kamu bisa memulihkan datamu setelah memasang ulang aplikasi atau berganti ponsel. Cadangan juga menyimpan model perangkatmu supaya kamu tahu cadangan mana yang perlu dipulihkan. Cadangan ini tidak menyinkronkan data antarperangkat, dan informasi Pro tidak disertakan. Apple yang menyimpan cadangan, dan kami tidak dapat mengakses atau membacanya.</p>
<p>Menghapus aplikasi tidak menghapus cadangan di iCloud. Untuk menghapus cadangan atau mematikan iCloud untuk Amberlume, buka Pengaturan di iPhone-mu, ketuk namamu, lalu ketuk iCloud.</p>
<h2>Lokasi</h2>
<p>Kamu bisa memilih kota dari daftar tanpa membagikan lokasimu. Jika kamu mengetuk “Gunakan lokasiku”, aplikasi meminta izin dan membaca lokasimu satu kali. Lokasi dibulatkan hingga sekitar satu kilometer dan disimpan di perangkatmu, karena waktu salat dihitung berdasarkan lokasi itu setiap hari. Lokasi tidak pernah dikirim kepada kami atau siapa pun, dan tidak disertakan dalam cadangan iCloud Amberlume.</p>
<p>Untuk mengganti lokasi yang tersimpan, pilih kota dari daftar. Kamu bisa mencabut izinnya di aplikasi Pengaturan perangkatmu.</p>
<h2>Pengingat</h2>
<p>Jika kamu mengaktifkan pengingat, aplikasi meminta izin untuk mengirim notifikasi. Perangkatmu sendiri yang menjadwalkannya. Tidak ada data yang dikirim melalui server.</p>
<h2>Membeli Pro</h2>
<p>Apple yang menangani pembayaran. Aplikasi tidak pernah melihat kartu atau detail pembayaranmu. Aplikasi hanya mengetahui dari Apple paket mana yang kamu miliki dan kapan berakhirnya, lalu menyimpannya di perangkatmu.</p>
<p>Apple memberikan laporan penjualan kepada pengembang. Jika di pengaturan perangkat kamu memilih untuk berbagi analitik dengan pengembang aplikasi, Apple juga dapat mengirimi kami laporan crash dan penggunaan. Kami tidak dapat mengetahui siapa kamu dari laporan itu. Lihat <a href="{APPLE}">kebijakan privasi Apple</a>.</p>
<h2>Siri dan tombol Tindakan</h2>
<p>Jika kamu menggunakan Amberlume dengan Siri, Apple memproses permintaanmu. Aplikasi hanya menerima perintahnya, misalnya menambah satu hitungan.</p>
<h2>Menghubungi kami</h2>
<p>Jika kamu mengirim email, kami memakai alamat dan pesanmu hanya untuk membalasmu. Kami menghapusnya saat tidak lagi diperlukan, atau lebih cepat jika kamu memintanya.</p>
<h2>Anak-anak</h2>
<p>Amberlume tidak mengumpulkan data pribadi dari siapa pun, termasuk anak-anak.</p>
<h2>Situs web ini</h2>
<p>Situs ini tidak memakai cookie dan tidak memiliki analitik. Hitungan di halaman utama tidak disimpan. Situs ini dihosting di GitHub Pages, dan GitHub dapat mencatat alamat IP pengunjung demi keamanan. Lihat <a href="{GITHUB}">pernyataan privasi GitHub</a>.</p>
<h2>Kontak dan hakmu</h2>
<p>Amberlume dibuat oleh Emre Baştaş, pengembang independen di Turki, yang menjadi pengendali data untuk email yang kamu kirim. Kamu bisa meminta untuk melihat, memperbaiki, atau menghapusnya. Hakmu berdasarkan Pasal 11 undang-undang perlindungan data Turki (KVKK) tetap berlaku, dan kamu juga bisa mengajukan pengaduan ke otoritas perlindungan data di negaramu. Kirim email ke {MAIL}.</p>
<p>Jika kebijakan ini berubah, versi baru dan tanggalnya akan ditampilkan di halaman ini.</p>'''),
    },
    'terms': {
        'en': ('Terms of use', 'The terms for using Amberlume and buying Pro.', 'Last updated: 25 December 2026', f'''
<p class="summary">Your use of Amberlume is governed by <a href="{EULA}">Apple’s standard license agreement</a>. The points below explain Pro and prayer times.</p>
<h2>Amberlume Pro</h2>
<p>You can get Pro as a monthly subscription, a yearly subscription or a one-time lifetime purchase. The price is shown in the app before you buy, and Apple charges your Apple Account.</p>
<ul>
<li>Monthly and yearly plans renew automatically unless you cancel at least 24 hours before the current period ends.</li>
<li>If you are offered a 7-day free trial with the yearly plan, it turns into a paid subscription when it ends unless you cancel at least 24 hours before.</li>
<li>Lifetime is a single payment and never renews. If you already have a subscription, buying lifetime does not cancel it. Cancel it yourself so you are not charged again.</li>
</ul>
<p>You can cancel in the Settings app of your device: tap your name, then Subscriptions. When Pro ends, its features lock again, but your counts and history are not deleted.</p>
<h2>Refunds</h2>
<p>Apple decides on refunds. You can ask for one at <a href="{REFUND}">reportaproblem.apple.com</a>. Your legal rights as a consumer are not affected.</p>
<h2>Prayer times</h2>
<p>Prayer times are calculated on your device with the method you choose. They can differ by a few minutes from the times announced where you live. If in doubt, follow your local mosque or religious authority.</p>
<h2>Contact</h2>
<p>Amberlume is made by Emre Baştaş. Write to {MAIL}.</p>'''),
        'tr': ('Kullanım koşulları', 'Amberlume uygulamasını kullanma ve Pro satın alma koşulları.', 'Son güncelleme: 25 Aralık 2026', f'''
<p class="summary">Amberlume uygulamasını kullanman <a href="{EULA}">Apple’ın standart lisans sözleşmesine</a> tabidir. Aşağıda Pro ve namaz vakitleriyle ilgili noktalar var.</p>
<h2>Amberlume Pro</h2>
<p>Pro’yu aylık abonelik, yıllık abonelik ya da tek seferlik ömür boyu satın alma olarak alabilirsin. Fiyatı almadan önce uygulamada görürsün, ücreti Apple, Apple hesabından tahsil eder.</p>
<ul>
<li>Aylık ve yıllık planlar, dönem bitmeden en az 24 saat önce iptal etmezsen kendiliğinden yenilenir.</li>
<li>Yıllık planda sana 7 günlük ücretsiz deneme sunulursa, bitmeden en az 24 saat önce iptal etmediğinde ücretli aboneliğe dönüşür.</li>
<li>Ömür boyu tek ödemedir, yenilenmez. Aboneliğin varken ömür boyu almak aboneliği iptal etmez. Yeniden ücret ödememek için onu ayrıca iptal et.</li>
</ul>
<p>İptal için cihazının Ayarlar uygulamasında adına, sonra Abonelikler’e dokun. Pro bitince özellikleri yeniden kilitlenir, ama sayıların ve geçmişin silinmez.</p>
<h2>İade</h2>
<p>İadeye Apple karar verir. İsteğini <a href="{REFUND}">reportaproblem.apple.com</a> adresinden yapabilirsin. Tüketici olarak yasal hakların saklıdır.</p>
<h2>Namaz vakitleri</h2>
<p>Vakitler, seçtiğin yönteme göre cihazında hesaplanır. Bulunduğun yerde ilan edilen vakitlerden birkaç dakika farklı olabilir. Emin olamazsan camindeki ya da yetkili dinî kurumun duyurduğu vakte uy.</p>
<h2>İletişim</h2>
<p>Amberlume uygulamasını Emre Baştaş yapıyor. Adres: {MAIL}.</p>'''),
        'fr': ('Conditions d’utilisation', 'Les conditions pour utiliser Amberlume et acheter Pro.', 'Dernière mise à jour : 25 décembre 2026', f'''
<p class="summary">Ton utilisation d’Amberlume est régie par le <a href="{EULA}">contrat de licence standard d’Apple</a>. Les points ci-dessous concernent Pro et les horaires de prière.</p>
<h2>Amberlume Pro</h2>
<p>Tu peux obtenir Pro avec un abonnement mensuel, un abonnement annuel ou un achat unique à vie. Le prix est affiché dans l’app avant l’achat, et Apple débite ton compte Apple.</p>
<ul>
<li>Les formules mensuelle et annuelle se renouvellent automatiquement, sauf si tu les annules au moins 24 heures avant la fin de la période en cours.</li>
<li>Si un essai gratuit de 7 jours t’est proposé avec la formule annuelle, il devient un abonnement payant à la fin, sauf si tu l’annules au moins 24 heures avant.</li>
<li>La formule à vie correspond à un paiement unique et ne se renouvelle jamais. Si tu as déjà un abonnement, acheter la formule à vie ne l’annule pas. Annule-le toi-même pour ne pas être débité à nouveau.</li>
</ul>
<p>Tu peux annuler dans l’app Réglages de ton appareil : touche ton nom, puis Abonnements. Quand Pro se termine, ses fonctions se verrouillent à nouveau, mais tes décomptes et ton historique ne sont pas supprimés.</p>
<h2>Remboursements</h2>
<p>C’est Apple qui décide des remboursements. Tu peux en demander un sur <a href="{REFUND}">reportaproblem.apple.com</a>. Tes droits légaux de consommateur restent inchangés.</p>
<h2>Horaires de prière</h2>
<p>Les horaires de prière sont calculés sur ton appareil avec la méthode que tu choisis. Ils peuvent différer de quelques minutes des horaires annoncés là où tu vis. En cas de doute, fie-toi à ta mosquée ou à l’autorité religieuse locale.</p>
<h2>Contact</h2>
<p>Amberlume est développée par Emre Baştaş. Écris à {MAIL}.</p>'''),
        'id': ('Ketentuan penggunaan', 'Ketentuan untuk menggunakan Amberlume dan membeli Pro.', 'Terakhir diperbarui: 25 Desember 2026', f'''
<p class="summary">Penggunaan Amberlume diatur oleh <a href="{EULA}">perjanjian lisensi standar Apple</a>. Poin di bawah ini menjelaskan Pro dan waktu salat.</p>
<h2>Amberlume Pro</h2>
<p>Kamu bisa mendapatkan Pro dengan langganan bulanan, langganan tahunan, atau pembelian sekali bayar untuk seumur hidup. Harganya ditampilkan di aplikasi sebelum kamu membeli, dan Apple menagihnya ke Akun Apple-mu.</p>
<ul>
<li>Paket bulanan dan tahunan diperpanjang otomatis kecuali kamu membatalkannya setidaknya 24 jam sebelum periode berjalan berakhir.</li>
<li>Jika kamu ditawari uji coba gratis 7 hari pada paket tahunan, uji coba itu berubah menjadi langganan berbayar saat berakhir, kecuali kamu membatalkannya setidaknya 24 jam sebelumnya.</li>
<li>Paket seumur hidup dibayar satu kali dan tidak pernah diperpanjang. Jika kamu sudah berlangganan, membeli paket seumur hidup tidak membatalkan langganan itu. Batalkan sendiri agar kamu tidak ditagih lagi.</li>
</ul>
<p>Kamu bisa membatalkan di aplikasi Pengaturan perangkatmu: ketuk namamu, lalu Langganan. Saat Pro berakhir, fiturnya terkunci lagi, tetapi hitungan dan riwayatmu tidak dihapus.</p>
<h2>Pengembalian dana</h2>
<p>Apple yang memutuskan pengembalian dana. Kamu bisa mengajukannya di <a href="{REFUND}">reportaproblem.apple.com</a>. Hak hukummu sebagai konsumen tidak terpengaruh.</p>
<h2>Waktu salat</h2>
<p>Waktu salat dihitung di perangkatmu dengan metode yang kamu pilih. Hasilnya bisa berbeda beberapa menit dari waktu yang diumumkan di tempat tinggalmu. Jika ragu, ikuti masjid atau otoritas agama setempat.</p>
<h2>Kontak</h2>
<p>Amberlume dibuat oleh Emre Baştaş. Kirim email ke {MAIL}.</p>'''),
    },
    'support': {
        'en': ('Support', 'Help with Amberlume: restoring Pro, cancelling, reminders and contact.', '', f'''
<p class="summary">Write to {MAIL}. Tell us your device model and what happened, and add a screenshot if you can.</p>
<h2>I bought Pro but it’s locked</h2>
<p>Open Settings in the app and tap “Restore purchases”. Use the Apple Account you bought it with. This also works on a new device.</p>
<h2>How do I cancel my subscription?</h2>
<p>Open Settings in the app and tap “Manage subscription”. You can also use the Settings app of your device: tap your name, then Subscriptions.</p>
<h2>How do I get a refund?</h2>
<p>Apple handles refunds. Sign in at <a href="{REFUND}">reportaproblem.apple.com</a>, choose the purchase and ask for a refund.</p>
<h2>My reminder doesn’t arrive</h2>
<p>In your iPhone’s Settings app, tap Notifications, then Amberlume, and allow notifications. After that, open Amberlume once so it can schedule upcoming reminders.</p>
<h2>Prayer times look wrong</h2>
<p>On the prayer times page, check your city and the calculation method. Different methods can give different times.</p>
<h2>I switched phones, and my history is missing</h2>
<p>Make sure you’re signed in to the same Apple Account on your new phone and that iCloud is turned on. Then open Settings in the app and tap “Restore from backup”. If you don’t see that option, no backup was found or iCloud can’t be reached right now. We don’t have a copy of your data.</p>'''),
        'tr': ('Destek', 'Amberlume için yardım: Pro’yu geri yükleme, iptal, hatırlatmalar ve iletişim.', '', f'''
<p class="summary">{MAIL} adresine yaz. Cihazının modelini ve ne olduğunu anlat, varsa ekran görüntüsü ekle.</p>
<h2>Pro aldım ama kilitli görünüyor</h2>
<p>Uygulamada Ayarlar’ı aç ve “Satın alımları geri yükle”ye dokun. Satın aldığın Apple hesabını kullan. Yeni cihazda da böyle yapılır.</p>
<h2>Aboneliğimi nasıl iptal ederim?</h2>
<p>Uygulamada Ayarlar’ı aç ve “Aboneliği yönet”e dokun. Cihazının Ayarlar uygulamasında adına, sonra Abonelikler’e dokunarak da yapabilirsin.</p>
<h2>Nasıl iade alırım?</h2>
<p>İadeye Apple bakar. <a href="{REFUND}">reportaproblem.apple.com</a> adresinde oturum aç, satın alımı seç ve iade iste.</p>
<h2>Hatırlatmam gelmiyor</h2>
<p>iPhone’unun Ayarlar uygulamasında Bildirimler’e, sonra Amberlume seçeneğine dokun ve bildirimlere izin ver. Ardından uygulamayı bir kez aç, sıradaki hatırlatmaları kursun.</p>
<h2>Namaz vakitleri yanlış görünüyor</h2>
<p>Namaz vakitleri sayfasında şehrini ve hesaplama yöntemini kontrol et. Yöntemler farklı vakitler verebilir.</p>
<h2>Telefon değiştirdim, geçmişim gelmedi</h2>
<p>Yeni telefonunda aynı Apple Hesabı’yla oturum açıldığını ve iCloud’un açık olduğunu kontrol et. Ardından uygulamada Ayarlar’ı açıp “Yedekten geri yükle”ye dokun. Bu seçeneği görmüyorsan yedek bulunamamıştır ya da iCloud’a şu an ulaşılamıyordur. Bizde verilerinin bir kopyası yoktur.</p>'''),
        'fr': ('Assistance', 'Aide pour Amberlume : restaurer Pro, annuler un abonnement, rappels et contact.', '', f'''
<p class="summary">Écris à {MAIL}. Indique le modèle de ton appareil et ce qui s’est passé, et ajoute une capture d’écran si tu peux.</p>
<h2>J’ai acheté Pro, mais c’est verrouillé</h2>
<p>Ouvre Réglages dans l’app et touche « Restaurer les achats ». Utilise le compte Apple avec lequel tu l’as acheté. Cela fonctionne aussi sur un nouvel appareil.</p>
<h2>Comment annuler mon abonnement ?</h2>
<p>Ouvre Réglages dans l’app et touche « Gérer l’abonnement ». Tu peux aussi passer par l’app Réglages de ton appareil : touche ton nom, puis Abonnements.</p>
<h2>Comment obtenir un remboursement ?</h2>
<p>Apple gère les remboursements. Connecte-toi sur <a href="{REFUND}">reportaproblem.apple.com</a>, choisis l’achat et demande un remboursement.</p>
<h2>Je ne reçois pas mon rappel</h2>
<p>Dans l’app Réglages de ton iPhone, touche Notifications, puis Amberlume, et autorise les notifications. Ouvre ensuite Amberlume une fois pour qu’elle programme les prochains rappels.</p>
<h2>Les horaires de prière semblent faux</h2>
<p>Sur la page des horaires de prière, vérifie ta ville et la méthode de calcul. Des méthodes différentes peuvent donner des horaires différents.</p>
<h2>J’ai changé de téléphone et mon historique a disparu</h2>
<p>Vérifie que tu es connecté au même compte Apple sur ton nouveau téléphone et qu’iCloud est activé. Ouvre ensuite Réglages dans l’app et touche « Restaurer une sauvegarde ». Si cette option n’apparaît pas, aucune sauvegarde n’a été trouvée ou iCloud est inaccessible pour le moment. Nous n’avons pas de copie de tes données.</p>'''),
        'id': ('Bantuan', 'Bantuan untuk Amberlume: memulihkan Pro, membatalkan langganan, pengingat, dan kontak.', '', f'''
<p class="summary">Kirim email ke {MAIL}. Sebutkan model perangkatmu dan apa yang terjadi, lalu sertakan tangkapan layar jika bisa.</p>
<h2>Saya sudah membeli Pro, tetapi masih terkunci</h2>
<p>Buka Pengaturan di aplikasi dan ketuk “Pulihkan pembelian”. Gunakan Akun Apple yang kamu pakai saat membeli. Cara ini juga berlaku di perangkat baru.</p>
<h2>Bagaimana cara membatalkan langganan?</h2>
<p>Buka Pengaturan di aplikasi dan ketuk “Kelola langganan”. Kamu juga bisa memakai aplikasi Pengaturan perangkatmu: ketuk namamu, lalu Langganan.</p>
<h2>Bagaimana cara meminta pengembalian dana?</h2>
<p>Apple yang menangani pengembalian dana. Masuk ke <a href="{REFUND}">reportaproblem.apple.com</a>, pilih pembeliannya, lalu ajukan pengembalian dana.</p>
<h2>Pengingat saya tidak muncul</h2>
<p>Di aplikasi Pengaturan iPhone-mu, ketuk Notifikasi, lalu Amberlume, dan izinkan notifikasi. Setelah itu, buka Amberlume sekali agar aplikasi bisa menjadwalkan pengingat berikutnya.</p>
<h2>Waktu salat tampak keliru</h2>
<p>Di halaman waktu salat, periksa kota dan metode perhitunganmu. Metode yang berbeda bisa memberikan waktu yang berbeda.</p>
<h2>Saya ganti ponsel dan riwayat saya hilang</h2>
<p>Pastikan kamu masuk ke Akun Apple yang sama di ponsel barumu dan iCloud aktif. Lalu buka Pengaturan di aplikasi dan ketuk “Pulihkan dari cadangan”. Jika pilihan itu tidak terlihat, cadangan tidak ditemukan atau iCloud sedang tidak dapat diakses. Kami tidak memiliki salinan datamu.</p>'''),
    },
}
