#!/usr/bin/env python3
"""Writes daily/index.html and daily/<language>/index.html: the page a shared daily puzzle opens on a phone
without Nosi. On an iPhone with Nosi the link opens the game itself (.well-known/apple-app-site-association).
Run from anywhere: python3 daily/build.py"""
import html, pathlib

HERE = pathlib.Path(__file__).resolve().parent
# The store links go in when every step is finished (Lazish, 28 Dec 2026); while one is empty the page says how to join the test.
ANDROID = "https://play.google.com/apps/testing/com.lazish.nosi"
IPHONE = "https://testflight.apple.com/join/dP4mPbZU"

# title, lead, open, no game yet, Android button, Android note, iPhone button, iPhone note, no link yet, how to join
TEXT = {
    "tr": ("Günün bulmacasını çözebilir misin?", "Bugün herkese aynı bulmaca, bir kez oynanır.", "Nosi'de aç", "Nosi sende yok mu?",
           "Android test sürümünü al", "Yalnızca Google Play hesabı test listesinde olanlarda çalışır.",
           "iPhone test sürümünü al", "Apple'ın TestFlight uygulamasıyla kurulur.", "Nosi hâlâ test ediliyor.", "Teste nasıl katılırım?"),
    "en": ("Can you solve today's puzzle?", "The same puzzle for everyone today, played once.", "Open in Nosi", "Don't have Nosi yet?",
           "Get the Android test version", "Works only for Google Play accounts on the test list.",
           "Get the iPhone test version", "Installs with Apple's TestFlight app.", "Nosi is still being tested.", "How to join the test"),
    "ru": ("Решишь сегодняшнюю головоломку?", "Сегодня у всех одна и та же головоломка, сыграть можно один раз.", "Открыть в Nosi", "Ещё нет Nosi?",
           "Тестовая версия для Android", "Работает только для аккаунтов Google Play из списка тестировщиков.",
           "Тестовая версия для iPhone", "Устанавливается через приложение TestFlight от Apple.", "Nosi ещё тестируется.", "Как присоединиться к тесту"),
    "es": ("¿Puedes resolver el puzle de hoy?", "Hoy es el mismo puzle para todos y se juega una vez.", "Abrir en Nosi", "¿Aún no tienes Nosi?",
           "Versión de prueba para Android", "Solo funciona con cuentas de Google Play de la lista de prueba.",
           "Versión de prueba para iPhone", "Se instala con la app TestFlight de Apple.", "Nosi aún está en pruebas.", "Cómo participar en la prueba"),
    "pt": ("Você consegue resolver o quebra-cabeça de hoje?", "Hoje é o mesmo para todos e só se joga uma vez.", "Abrir no Nosi", "Ainda não tem o Nosi?",
           "Versão de teste para Android", "Só funciona com contas do Google Play na lista de teste.",
           "Versão de teste para iPhone", "Instala-se com o app TestFlight da Apple.", "O Nosi ainda está em teste.", "Como participar do teste"),
    "de": ("Schaffst du das heutige Rätsel?", "Heute für alle dasselbe Rätsel, nur einmal spielbar.", "In Nosi öffnen", "Noch kein Nosi?",
           "Android-Testversion holen", "Funktioniert nur mit Google-Play-Konten auf der Testliste.",
           "iPhone-Testversion holen", "Wird mit Apples App TestFlight installiert.", "Nosi wird noch getestet.", "So machst du beim Test mit"),
    "ar": ("هل تستطيع حل لغز اليوم؟", "اللغز نفسه للجميع اليوم، ويُلعب مرة واحدة.", "افتح في Nosi", "ليس لديك Nosi بعد؟",
           "احصل على نسخة أندرويد التجريبية", "تعمل فقط لحسابات Google Play المسجلة في قائمة الاختبار.",
           "احصل على نسخة iPhone التجريبية", "تُثبَّت عبر تطبيق TestFlight من Apple.", "ما زالت Nosi قيد الاختبار.", "كيف تنضم إلى الاختبار"),
    "ja": ("今日のパズル、解ける？", "今日は全員同じパズル。遊べるのは一度だけです。", "Nosiで開く", "Nosiをまだ持っていない？",
           "Android版テストに参加", "テストリストに登録されたGoogle Playアカウントでのみ使えます。",
           "iPhone版テストに参加", "AppleのTestFlightアプリでインストールします。", "Nosiはまだテスト中です。", "テストへの参加方法"),
    "id": ("Bisakah kamu memecahkan teka-teki hari ini?", "Teka-teki yang sama untuk semua hari ini, dimainkan sekali.", "Buka di Nosi", "Belum punya Nosi?",
           "Dapatkan versi uji Android", "Hanya untuk akun Google Play yang ada di daftar penguji.",
           "Dapatkan versi uji iPhone", "Dipasang lewat aplikasi TestFlight dari Apple.", "Nosi masih diuji.", "Cara ikut menguji"),
    "zh": ("你能解开今天的谜题吗？", "今天所有人的谜题都一样，只能玩一次。", "在 Nosi 中打开", "还没有 Nosi？",
           "获取安卓测试版", "仅限测试名单中的 Google Play 账号使用。",
           "获取 iPhone 测试版", "通过 Apple 的 TestFlight 应用安装。", "Nosi 仍在测试中。", "如何参加测试"),
}


def page(lang, home):
    raw = TEXT[lang]
    title, lead, open_, none, android, android_note, iphone, iphone_note, testing, join_text = (html.escape(t, quote=False) for t in raw)
    front = "/tr/" if lang == "tr" else "/"
    join = f'<a href="{front}">{join_text}</a>'  # the homepage says how to ask for a place
    url = "https://nosigame.me/daily/" + ("" if home else lang + "/")
    picture = "tr" if lang == "tr" else "en"
    attr = html.escape(raw[0]), html.escape(raw[1])
    ask = f'<p class="store-hint">{testing} {join}</p>'
    android_part = f'<a class="store-button" href="{ANDROID}">{android}</a>\n      <p class="store-hint">{android_note} {join}</p>'
    iphone_part = f'<a class="store-button" href="{IPHONE}">{iphone}</a>\n      <p class="store-hint">{iphone_note}</p>'
    if ANDROID or IPHONE:
        get = (f'<div class="android-only">\n      {android_part if ANDROID else ask}\n    </div>\n'
               f'    <div class="iphone-only">\n      {iphone_part if IPHONE else ask}\n    </div>')
    else:
        get = ask
    # /daily/ itself goes on to the reader's language; each language keeps its own page for the preview card.
    choose = ("""
  <script>
    var ids = %s, id = (navigator.language || "en").slice(0, 2).toLowerCase();
    if (id === "in") id = "id";
    location.replace("/daily/" + (ids.indexOf(id) < 0 ? "en" : id) + "/");
  </script>""" % str(list(TEXT)).replace("'", '"')) if home else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}"{' dir="rtl"' if lang == "ar" else ""}>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Nosi: {title}</title>{choose}
  <meta name="description" content="{attr[1]}">
  <meta name="robots" content="noindex">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Nosi">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{attr[0]}">
  <meta property="og:description" content="{attr[1]}">
  <meta property="og:image" content="https://nosigame.me/img/og-{picture}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/img/icon.png" type="image/png">
  <link rel="stylesheet" href="/style.css">
  <style>
    main {{ padding-block: 40px 64px; }}
    h1 {{ max-width: none; }}
    h2 {{ margin: 48px 0 16px; }}
    .android .iphone-only, .iphone .android-only {{ display: none; }}
    .android-only + .iphone-only {{ margin-top: 24px; }}
  </style>
  <script>
    var ua = navigator.userAgent;
    var iphone = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
    document.documentElement.className = iphone ? "iphone" : /Android/.test(ua) ? "android" : "";
  </script>
</head>
<body>
  <header class="site-header">
    <div class="wrap header-inner"><a class="wordmark" href="{front}">Nosi</a></div>
  </header>
  <main class="wrap">
    <h1>{title}</h1>
    <p class="hero-lead">{lead}</p>
    <a class="store-button" href="nosi://daily">{open_}</a>
    <h2>{none}</h2>
    {get}
  </main>
</body>
</html>
"""


for lang in TEXT:
    (HERE / lang).mkdir(exist_ok=True)
    (HERE / lang / "index.html").write_text(page(lang, False), encoding="utf-8")
(HERE / "index.html").write_text(page("en", True), encoding="utf-8")
