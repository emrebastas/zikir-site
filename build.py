"""Run: python3 build.py   Writes every page of the site from the copy below (EN at /, TR at /tr/)."""
import hashlib, html, math, os

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = '/zikir-site'  # '' once the site has its own domain
SITE = 'https://emrebastas.github.io' + BASE
MAIL = '<a href="mailto:hi@emrebastas.com">hi@emrebastas.com</a>'
EULA = 'https://www.apple.com/legal/internet-services/itunes/dev/stdeula/'
REFUND = 'https://reportaproblem.apple.com'
APPLE = 'https://www.apple.com/legal/privacy/'
GITHUB = 'https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement'

UI = {
    'en': dict(base='/', skip='Skip to content', lang='Language', privacy='Privacy', terms='Terms', support='Support',
               foot='Made by Emre Baştaş, 2026', nav='Footer', lost='This page doesn’t exist', back='Go to the home page'),
    'tr': dict(base='/tr/', skip='İçeriğe geç', lang='Dil', privacy='Gizlilik', terms='Koşullar', support='Destek',
               foot='Yapan: Emre Baştaş, 2026', nav='Alt menü', lost='Böyle bir sayfa yok', back='Ana sayfaya git'),
}

HOME = {
    'en': dict(
        title='Amberlume: a calm dhikr counter for iPhone',
        desc='Prayer beads on your iPhone. No ads, no account, works offline.',
        h1='Prayer beads, one tap at a time',
        lead='Amberlume is a calm dhikr counter for iPhone. No ads, no account, and it works offline.',
        soon='Coming soon on the App Store', tap='Tap to count', label='Tap to count one Subhanallah',
        facts=[('Worship is always free', 'The counter, the tesbihat after prayer, the ready dhikrs and prayer times cost nothing.'),
               ('It stays with you', 'Your counts, history and selected city stay on your device and, if enabled, in your own iCloud account. We never receive them.'),
               ('Pro adds comfort', 'More widgets, reminders for all five prayers, your whole history and close-up beads. Pay monthly, yearly or once.')]),
    'tr': dict(
        title='Amberlume: iPhone için sakin bir zikirmatik',
        desc='iPhone’unda tespih. Reklam yok, hesap yok, internetsiz çalışır.',
        h1='Tespihin, <span class="keep">tane tane</span> elinde',
        lead='Amberlume, iPhone için sakin bir zikirmatik. Reklam yok, hesap yok, internetsiz çalışır.',
        soon='Yakında App Store’da', tap='Saymak için dokun', label='Saymak için dokun: bir Sübhânallâh',
        facts=[('İbadet hep ücretsiz', 'Sayaç, namaz sonrası tesbihat, hazır zikirler ve namaz vakitleri için para ödemezsin.'),
               ('Sende kalır', 'Sayıların, geçmişin ve seçtiğin şehir cihazında ve açıksa kendi iCloud hesabında kalır. Bize hiç ulaşmaz.'),
               ('Pro konfor ekler', 'Daha çok widget, beş vaktin hepsine hatırlatma, bütün geçmişin ve yakın plan tespih. Aylık, yıllık ya da bir kez ödersin.')]),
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
    },
}


def ver(name):
    return hashlib.md5(open(os.path.join(ROOT, name), 'rb').read()).hexdigest()[:8]


def shell(lang, path, title, desc, main, script='', lost=False):
    u = UI[lang]
    en, tr = f'{BASE}/{path}', f'{BASE}/tr/{path}'
    origin = SITE[:len(SITE) - len(BASE)] if BASE else SITE
    cur = lambda l: ' aria-current="page"' if l == lang and not lost else ''
    links = ''.join(f'<a href="{BASE}{u["base"]}{p}/">{u[p]}</a>' for p in ('privacy', 'terms', 'support'))
    seo = '<meta name="robots" content="noindex">' if lost else f'''<link rel="canonical" href="{origin}{en if lang == 'en' else tr}">
<link rel="alternate" hreflang="en" href="{origin}{en}">
<link rel="alternate" hreflang="tr" href="{origin}{tr}">
<link rel="alternate" hreflang="x-default" href="{origin}{en}">'''
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{seo}
<link rel="icon" href="{BASE}/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{BASE}/styles.css?v={ver('styles.css')}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta name="theme-color" content="#04130f">
</head>
<body>
<a class="skip" href="#main">{u['skip']}</a>
<header class="site-header"><div class="frame">
<a class="brand" href="{BASE}{u['base']}">Amberlume</a>
<nav class="langs" aria-label="{u['lang']}"><a href="{en}" lang="en" hreflang="en" aria-label="English"{cur('en')}>EN</a><a href="{tr}" lang="tr" hreflang="tr" aria-label="Türkçe"{cur('tr')}>TR</a></nav>
</div></header>
<main id="main">
{main}
</main>
<footer class="site-footer"><div class="frame"><div>
<nav aria-label="{u['nav']}">{links}</nav>
<p>{u['foot']}</p>
</div></div></footer>
{script}</body>
</html>
'''


def rosary():
    """33 beads on a ring that opens at the bottom, where the imame and the tassel hang."""
    cx, cy, r, gap = 250, 250, 212, 0.17
    span = 2 * math.pi - 2 * gap
    beads = ''
    for i in range(33):
        a = math.pi / 2 - gap - 0.02 - (span - 0.04) * i / 32  # from the right of the imame, upwards
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        beads += (f'<g class="b"><circle cx="{x:.1f}" cy="{y:.1f}" r="15.5" fill="url(#dark)"/>'
                  f'<circle class="lit" cx="{x:.1f}" cy="{y:.1f}" r="15.5" fill="url(#amber)"/></g>')
    threads = ''
    for i in range(15):
        f = i / 14 - 0.5
        n = 72 * (0.88 + 0.12 * math.cos(i * 1.7))
        threads += f'<path d="M250 520Q{250 + math.sin(f * .15) * 36:.1f} 556 {250 + math.sin(f * .42) * n:.1f} {520 + math.cos(f * .42) * n:.1f}"/>'
    return f'''<svg viewBox="0 0 500 600" aria-hidden="true"><defs>
<radialGradient id="amber" cx=".36" cy=".3" r=".75"><stop offset="0" stop-color="#ffe2a8"/><stop offset=".25" stop-color="#ffc067"/><stop offset=".55" stop-color="#e8891f"/><stop offset=".8" stop-color="#b2530b"/><stop offset="1" stop-color="#5e2304"/></radialGradient>
<radialGradient id="dark" cx=".36" cy=".3" r=".75"><stop offset="0" stop-color="#8a6040"/><stop offset=".45" stop-color="#5b3a22"/><stop offset="1" stop-color="#22140b"/></radialGradient>
<linearGradient id="imame"><stop offset="0" stop-color="#ffcf86"/><stop offset=".45" stop-color="#e08a24"/><stop offset="1" stop-color="#6a2a05"/></linearGradient>
<linearGradient id="tassel" gradientUnits="userSpaceOnUse" x1="0" y1="520" x2="0" y2="592"><stop offset="0" stop-color="#d6a05a"/><stop offset="1" stop-color="#965a28" stop-opacity=".35"/></linearGradient></defs>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#be8c50" stroke-opacity=".35" stroke-width="2"/>
<path d="M250 500V520" stroke="#be8c50" stroke-width="3"/>
<g fill="none" stroke="url(#tassel)" stroke-width="2.4" stroke-linecap="round">{threads}</g>
<circle cx="250" cy="520" r="7.5" fill="#d9a25a"/>
<path d="M238 446Q250 440 262 446L258 496Q250 506 242 496Z" fill="url(#imame)"/>
{beads}</svg>'''


def home(lang):
    c = HOME[lang]
    facts = ''.join(f'<section><h2>{h}</h2><p>{p}</p></section>' for h, p in c['facts'])
    main = f'''<div class="hero"><div class="frame">
<div><h1>{c['h1']}</h1><p class="lead">{c['lead']}</p><p class="soon">{c['soon']}</p></div>
<button class="rosary" type="button" aria-label="{c['label']}">{rosary()}
<span class="inside"><span class="ar" lang="ar" dir="rtl">سُبْحَانَ اللّٰهِ</span><span class="n">0</span><span class="how">{c['tap']}</span></span></button>
<p class="said" role="status"></p>
</div></div>
<div class="facts"><div class="frame"><div>{facts}</div></div></div>'''
    return shell(lang, '', c['title'], c['desc'], main, f'<script src="{BASE}/count.js?v={ver("count.js")}"></script>\n')


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(text)


for lang in ('en', 'tr'):
    pre = '' if lang == 'en' else 'tr/'
    write(pre + 'index.html', home(lang))
    for page, by_lang in TEXT.items():
        title, desc, date, body = by_lang[lang]
        dated = f'<p class="date">{date}</p>' if date else ''
        write(f'{pre}{page}/index.html', shell(lang, page + '/', f'{title}: Amberlume', desc,
              f'<div class="frame"><article class="prose"><h1>{title}</h1>{dated}{body}</article></div>'))
lost = ''.join(f'<p lang="{l}">{"" if l == "en" else UI[l]["lost"] + ". "}<a href="{BASE}{UI[l]["base"]}">{UI[l]["back"]}</a></p>' for l in ('en', 'tr'))
write('404.html', shell('en', '', 'Page not found: Amberlume', 'Page not found', f'<div class="frame"><article class="prose"><h1>{UI["en"]["lost"]}</h1>{lost}</article></div>', lost=True))
