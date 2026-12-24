# -*- coding: utf-8 -*-
"""
LSK HOME PC v2 — генератор страниц.
Общий шаблон (шапка, футер, фоновая система) + контент каждой страницы.
Запуск: python build.py в папке сайта.
"""
import os

SITE = os.path.dirname(os.path.abspath(__file__))
PHONE_RAW = '+7 908 133-87-06'
PHONE_HREF = 'tel:+79081338706'
TG = 'https://t.me/lsk_pc'
WA = 'https://wa.me/79081338706'
VK = 'https://vk.ru/lsk_home_pc'
AVITO = 'https://www.avito.ru/brands/c2161265357b3351855804b6394de283'
SITE_URL = 'https://ganjik36rus-create.github.io/pc/'
OG_IMG = SITE_URL + 'assets/brand/social-og.jpg' if os.path.exists(os.path.join(SITE,'assets','brand','social-og.jpg')) else SITE_URL + 'assets/hero/tower_front.webp'
OG_IMG = SITE_URL + 'assets/brand/hero-brand.webp'

NAV = [
    ('index.html', 'Главная'),
    ('services.html', 'Услуги'),
    ('works.html', 'Примеры работ'),
    ('assembly.html', 'Сборка ПК'),
    ('webai.html', 'Сайты под ключ'),
    ('about.html', 'О сервисе'),
    ('reviews.html', 'Отзывы'),
    ('contacts.html', 'Контакты'),
]

# иконки (inline SVG, stroke-стиль)
def ic(name):
    paths = {
      'monitor': '<rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
      'laptop': '<rect x="4" y="5" width="16" height="11" rx="2"/><path d="M2 19h20"/>',
      'gamepad': '<path d="M6 8h12a5 5 0 0 1 0 10H6a4 4 0 0 1-3.7-5.5A4 4 0 0 1 6 8Z"/><path d="M9 11v3m-1.5-1.5h3"/><circle cx="17" cy="12" r=".8" fill="currentColor"/>',
      'stethoscope': '<path d="M6 4a2 2 0 0 1 4 0c0 4-2 6-2 9a3 3 0 0 0 6 0c0-3 2-5 2-9"/><circle cx="17" cy="17" r="3"/>',
      'fan': '<circle cx="12" cy="12" r="2"/><path d="M12 10c0-3 1-6 4-6 2 0 3 2 2 5M14 12c3 0 6 1 6 4 0 2-2 3-5 2M12 14c0 3-1 6-4 6-2 0-3-2-2-5M10 12c-3 0-6-1-6-4 0-2 2-3 5-2"/>',
      'build': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 7h6M9 11h6M9 15h4"/>',
      'chip': '<rect x="7" y="7" width="10" height="10" rx="1.5"/><path d="M10 3v3M14 3v3M10 18v3M14 18v3M3 10h3M3 14h3M18 10h3M18 14h3"/>',
      'disk': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.5"/>',
      'truck': '<path d="M2 6h12v10H2zM14 9h4l3 3v4h-7"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
      'tool': '<path d="M14.7 6.3a4 4 0 0 0-5 5L4 17l-1 4 4-1 5.7-5.7a4 4 0 0 0 5-5l-3 3-2-2 3-3Z"/>',
      'search': '<circle cx="11" cy="11" r="7"/><path d="m16.5 16.5 4 4"/>',
      'shield': '<path d="M12 3l8 3v5c0 4.5-3 7.5-8 9-5-1.5-8-4.5-8-9V6l8-3Z"/><path d="m9 12 2.5 2.5L15 10"/>',
      'check': '<path d="m5 12 5 5L20 7"/>',
      'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
      'pin': '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11Z"/><circle cx="12" cy="10" r="2.5"/>',
      'phone': '<path d="M5 4h4l1.5 4-2 1.5a13 13 0 0 0 6 6L16 14l4 1.5V19a2 2 0 0 1-2 2A15 15 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
      'telegram': '<path d="m21 4-18 7 5.5 2L9 19l4.5-4.5L21 4Zm-13.5 9L20 6"/>',
      'spark': '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/>',
      'heart': '<path d="M12 20s-8-4.7-8-11a4.5 4.5 0 0 1 8-2.6A4.5 4.5 0 0 1 20 9c0 6.3-8 11-8 11Z"/>',
    }
    return ('<svg width="%s" height="%s" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
            % (W, W, paths[name]))

# ============================================================ СЕЗОННОЕ ОФОРМЛЕНИЕ (НГ 2027)
# ЕДИНЫЙ ПЕРЕКЛЮЧАТЕЛЬ — в js/config.js (window.LSK_SEASON.enabled).
# Здесь задаётся плотность снега на каждой странице. После праздников:
#   config.js -> enabled:false  => снег, иней и надписи исчезают по всему сайту.
SNOW_PER_PAGE = {
    'home': 16,        # главная — чуть заметнее всех
    'assembly': 8,
    'webai': 6,
    'reviews': 5,
    'contacts': 5,
    'about': 4,
    'services': 3,     # услуги — почти незаметен
    'works': 2,        # галерея работ — практически отсутствует
}

# глобальная замена по шаблону: @I:имя@ -> иконка
import re as _re
def render(t):
    return _re.sub(r'@I:(\w+)@', lambda m: ic(m.group(1)), t)

W = 24

BASE_HEAD = '''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="css/style.css">
<link rel="stylesheet" href="css/seasonal.css">
<script src="js/config.js"></script>
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{ogimg}">
<meta property="og:url" content="{url}">
<link rel="canonical" href="{url}">
<script type="application/ld+json">{schema}</script>
</head>
'''

HEADER = '''<body class="page-{page}" data-page="{page}" data-snow="{snow}">
<div class="page-fx" aria-hidden="true">
{pholayers}
  <div class="season-wash ny-only"></div>
</div>
<header class="header">
  <div class="wrap bar">
    <a class="logo" href="index.html" aria-label="LSK HOME PC — на главную">
      <span class="mark">LSK</span>
      <span class="logo-word"><b>HOME</b><span class="accent">PC</span></span>
      <span class="ny-spark ny-only" aria-hidden="true">✦</span>
    </a>
    <nav class="nav" id="nav" aria-label="Основная навигация">
{navlinks}
    </nav>
    <div class="bar-cta">
      <a class="bar-phone" href="{phonehref}">{phone}</a>
      <a class="btn btn-primary btn-sm" href="contacts.html#form">Заявка</a>
      <button class="burger" aria-expanded="false" aria-controls="nav" aria-label="Меню">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>
<main id="main">'''

FOOTER = '''</main>
<footer class="footer">
  <div class="wrap">
    <div class="cols">
      <div>
        <a class="logo" href="index.html"><span class="mark">LSK</span><span class="logo-word"><b>HOME</b><span class="accent">PC</span></span></a>
        <p class="note">Ремонт и сборка компьютеров, ноутбуков и консолей. Диагностика честная, работы — по делу.</p>
        <p class="slogan">ТЕХНОЛОГИИ ДОЛЖНЫ РАБОТАТЬ</p>
      </div>
      <div>
        <h3>Страницы</h3>
        <ul>{footerlinks}</ul>
      </div>
      <div>
        <h3>Связь</h3>
        <ul>
          <li><a href="{phonehref}">{phone}</a></li>
          <li><a href="{tg}" target="_blank" rel="noopener">Telegram — @lsk_pc</a></li>
          <li><a href="{wa}" target="_blank" rel="noopener">WhatsApp</a></li>
          <li><a href="{vk}" target="_blank" rel="noopener">ВКонтакте</a></li>
          <li><a href="{avito}" target="_blank" rel="noopener">Авито · отзывы и прайс</a></li>
        </ul>
      </div>
    </div>
    <div class="copy">
      <span>© <span id="year">2026</span> LSK HOME PC · Лиски, ул. Титова, 17</span>
      <a href="contacts.html#form">Оставить заявку →</a>
    </div>
  </div>
</footer>
<script src="js/snow.js"></script>
<script src="js/main.js"></script>
</body>
</html>'''

FORM = '''<section class="section" id="form"><div class="wrap">
  <div class="sec-head"><p class="kicker">Заявка</p><h2>{heading}</h2><p>{leaddesc}</p></div>
  <form id="lead-form" class="form-grid" novalidate>
    <input type="text" name="hp" class="hp" tabindex="-1" autocomplete="off">
    <div class="field"><label for="f-name">Имя</label><input id="f-name" name="name" type="text" required minlength="2" placeholder="Как вас зовут"></div>
    <div class="field"><label for="f-phone">Телефон или канал связи</label><input id="f-phone" name="phone" type="text" required placeholder="+7 … · Telegram · WhatsApp"></div>
    <div class="field">
      <label for="f-device">Что чиним / собираем</label>
      <select id="f-device" name="device">
        <option value="pc">Компьютер / ПК</option>
        <option value="laptop">Ноутбук</option>
        <option value="gaming">Игровой ПК</option>
        <option value="console">Консоль</option>
        <option value="build">Сборка под задачу</option>
        <option value="upgrade">Апгрейд / модернизация</option>
        <option value="data">Восстановление данных</option>
        <option value="other">Другое</option>
      </select>
    </div>
    <div class="field"><label for="f-time">Когда удобно связаться</label><input id="f-time" name="time" type="text" placeholder="Например: вечером или в выходные"></div>
    <div class="field full"><label for="f-msg">Опишите проблему или задачу</label><textarea id="f-msg" name="message" required minlength="5" placeholder="Что случилось / что хотите получить?"></textarea></div>
    <label class="consent"><input type="checkbox" required checked> Согласен на обработку персональных данных для ответа на заявку</label>
    <div class="form-note" role="status"></div>
    <button type="submit" class="btn btn-primary btn-block">Отправить заявку</button>
  </form>
</div></section>'''

CTA = '''<section class="section"><div class="wrap">
  <div class="cta reveal">
    <h2>{heading}</h2>
    <p>{text}</p>
    <div class="actions">
      <a class="btn btn-primary" href="contacts.html#form">Оставить заявку</a>
      <a class="btn btn-ghost" href="{phonehref}">Позвонить {phone}</a>
    </div>
  </div>
</div></section>'''

SCHEMA_LOCAL = '''{
 "@context":"https://schema.org",
 "@type":"LocalBusiness",
 "name":"LSK HOME PC",
 "description":"Ремонт компьютеров, ноутбуков и консолей. Сборка и модернизация ПК.",
 "telephone":"+79081338706",
 "priceRange":"от 450 ₽",
 "address":{"@type":"PostalAddress","streetAddress":"ул. Титова, 17","addressLocality":"Лиски","addressCountry":"RU"},
 "sameAs":["%TG%","%VK%","%AVITO%"]
}'''

def page(file_name, page_cls, title, desc, body, schema=None, bg=None):
    url = SITE_URL + file_name if file_name != 'index.html' else SITE_URL
    navlinks = '\n'.join(
        '      <a href="%s"%s>%s</a>' % (f, ' aria-current="page"' if f == file_name else '', t)
        for f, t in NAV)
    footerlinks = '\n'.join('          <li><a href="%s">%s</a></li>' % (f, t) for f, t in NAV)
    # фоновый слой: вся новогодняя сцена целиком (css .ny-scene-layer),
    # виден при включённом сезоне. Старые фото-слои убраны полностью.
    layers = ''
    if bg:
        layers = '      <div class="ny-scene-layer" aria-hidden="true"></div>\n'
    head = BASE_HEAD.format(title=title, desc=desc, url=url, ogimg=OG_IMG,
                            schema=(schema or SCHEMA_LOCAL).replace('%TG%', TG).replace('%VK%', VK).replace('%AVITO%', AVITO))
    snow_n = SNOW_PER_PAGE.get(page_cls, 0)
    html = (head + HEADER
            .format(page=page_cls, phonehref=PHONE_HREF, phone=PHONE_RAW,
                    navlinks=navlinks, pholayers=layers, snow=snow_n)
            + body
            + FOOTER.format(phonehref=PHONE_HREF, phone=PHONE_RAW, tg=TG, wa=WA, vk=VK, avito=AVITO,
                            footerlinks=footerlinks))
    html = render(html)
    for _tok, _val in (('%TG%', TG), ('%VK%', VK), ('%AVITO%', AVITO)):
        html = html.replace(_tok, _val)
    with open(os.path.join(SITE, file_name), 'w', encoding='utf-8') as f:
        f.write(html)
    print('written:', file_name, len(html), 'bytes')

# ============================================================ ГЛАВНАЯ
SERVICES_SHORT = [
    ('monitor','Ремонт компьютеров','Не включается, тормозит, вылетает — ищем причину и чиним.','remont'),
    ('laptop','Ремонт ноутбуков','Экраны, петли, клавиатуры, перегрев, замена термопасты.','remont'),
    ('gamepad','Игровые ПК и консоли','Диагностика под нагрузкой, чистка, ремонт и настройка.','sborka-04'),
    ('build','Сборка ПК под задачу','Игровой или рабочий компьютер без лишних переплат.','sborka-02'),
    ('search','Диагностика','Компьютер не включается? Сначала найдём причину, потом чиним.','diagnostika-03'),
    ('fan','Чистка и охлаждение','Замена термопасты, прокладка термопрокладок, чистка от пыли.','chystka-ventilyatora'),
]

body = '''
<section class="hero">
  <div class="wrap hero-inner">
    <p class="kicker">Компьютерный сервис · Лиски</p>
    <p class="ny-pill ny-only" aria-hidden="true"><span class="flake">❆</span>Новый год · новые возможности · надёжная техника</p>
    <h1>Ремонт и сборка компьютеров, которые должны работать — <span class="accent">по-настоящему</span></h1>
    <p class="sub">Качественный ремонт ПК, ноутбуков и консолей в городе. Диагностика честная, сметы понятные, результат — на фото. Аппаратура проверена под нагрузкой до выдачи.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="#services">Смотреть услуги</a>
      <a class="btn btn-ghost" href="%TG%" target="_blank" rel="noopener">Написать в Telegram</a>
    </div>
    <div class="stats reveal">
      <div class="stat"><b><em>5,0</em> ★</b><span>87 отзывов на Авито · рейтинг 5.0</span></div>
      <div class="stat"><b>от 450 ₽</b><span>стоимость работ, без скрытых наценок</span></div>
      <div class="stat"><b><em>1 день</em></b><span>типовые работы: чистка и термопаста</span></div>
      <div class="stat"><b>Выезд</b><span>к клиенту по городу и району</span></div>
    </div>
  </div>
  <div class="hero-visual" aria-hidden="true"><img src="assets/hero/tower_front.webp" alt="" loading="lazy"></div>
</section>

<section class="section section-tight" id="services"><div class="wrap">
  <div class="sec-head"><p class="kicker">Услуги</p><h2>Чем мы занимаемся</h2><p>Шесть основных направлений — от срочного ремонта до сборки компьютера под конкретную задачу.</p></div>
  <div class="grid grid-3">
'''
def cta(**kw):
    return CTA.format(phonehref=PHONE_HREF, **kw)

for i, (icname, h, p, img) in enumerate(SERVICES_SHORT):
    body += '''
    <a class="card reveal" %s href="services.html">%s
      <h3>%s</h3><p>%s</p>
      <span class="price-tag">Подробнее об услуге →</span>
    </a>''' % ('data-delay="%d"' % (i % 3) if i else '', ic(icname), h, p)
body += '''
  </div>
  <p style="margin-top:1.6rem"><a class="btn btn-ghost" href="services.html">Все услуги и цены →</a></p>
</div></section>
'''

# последние работы — из артефакта works (реальные фото)
WORK_TITLES = [
    ('01-sborka-belyj-korpuss','Сборка ПК','Белый корпус, аккуратная укладка кабелей'),
    ('10-kontrol-temperatury','Диагностика','Проверка температур под нагрузкой'),
    ('23-remont-videokarty','Ремонт видеокарт','Восстановление после стресс-теста'),
    ('17-termopasta-macro','Обслуживание','Замена термопасты, чистка радиатора'),
]
body += '''
<section class="section" id="works"><div class="wrap">
  <div class="sec-head"><p class="kicker">Примеры работ</p><h2>Наши работы — вживую</h2><p>Все фотографии сделаны в нашей мастерской. Никаких стоков и рендеров.</p></div>
  <div class="shots">
'''
for i, (slug, cat, cap) in enumerate(WORK_TITLES):
    body += '''
    <button class="shot reveal" data-cat="%s" data-title="%s" data-meta="%s" type="button" aria-label="Увеличить фото: %s">
      <img src="assets/works/%s.webp" alt="%s — работа LSK HOME PC, Лиски" loading="lazy" decoding="async">
      <span class="cap"><b>%s</b><span>%s</span></span>
    </button>''' % (cat, cap, '', cap, slug, cat + ' — работа LSK HOME PC, Лиски', cap, 'Лиски · LSK HOME PC')
body += '''
  </div>
  <p style="margin-top:1.6rem"><a class="btn btn-ghost" href="works.html">Смотреть все работы →</a></p>
</div></section>
'''

# преимущества
ADV = [
    ('shield','Честная диагностика','Сначала находим причину — потом называем цену. Ничего «на всякий случай».'),
    ('clock','Ремонт в срок','Договорились о сроке — держим его. Типовые работы делаем в день обращения.'),
    ('search','Проверка под нагрузкой','Выдаём технику только после тестов: температуры, стресс-тесты, проверка портов.'),
    ('heart','Понятно для клиента','Показываем, что и зачем делаем. Фото результата отправляем в мессенджер.'),
]
body += '''
<section class="section" id="why"><div class="wrap">
  <div class="sec-head"><p class="kicker">Почему мы</p><h2>Сервис, за который не стыдно</h2></div>
  <div class="grid grid-2">
'''
for i, (icname, h, p) in enumerate(ADV):
    body += '''
    <div class="adv reveal" %s>
      <span class="tick">%s</span>
      <div><h3>%s</h3><p>%s</p></div>
    </div>''' % ('data-delay="%d"' % (i+1) if i else '', ic(icname), h, p)
body += '''
  </div>
</div></section>
'''

# как мы работаем — шаги
STEPS = [
    ('Заявка','Пишем или звоните. Разбираемся, что случилось с техникой.'),
    ('Диагностика','Осматриваем и тестируем. Называем точную причину.'),
    ('Согласование','Смета до начала работ — без сюрпризов на выходе.'),
    ('Результат','Чиним, проверяем под нагрузкой и выдаём с рекомендациями.'),
]
body += '''
<section class="section" id="steps"><div class="wrap">
  <div class="sec-head"><p class="kicker">Как это происходит</p><h2>Четыре шага от заявки до результата</h2></div>
  <div class="steps">
'''
for i, (h, p) in enumerate(STEPS):
    body += '''
    <div class="step reveal" %s><span class="num">0%d</span><h3>%s</h3><p>%s</p></div>''' % ('data-delay="%d"' % i if i else '', i+1, h, p)
body += '''
  </div>
</div></section>
'''

# Цифровые решения — LSK WEB & AI (краткая секция на главной)
WEBAI_SHORT = [
    ('webai-cover','Сайты под ключ','Веб-студия LSK WEB & AI'),
    ('auto-master','Автосервисы','Каталог услуг, запись онлайн'),
    ('online-store','Интернет-магазины','Витрина товаров и Orders'),
    ('ai-content','ИИ-контент','Генерация контента для бизнеса'),
]
body += '''
<section class="section" id="webai"><div class="wrap">
  <div class="sec-head"><p class="kicker">Цифровые решения</p><h2>Сайты под ключ — <span class="accent">LSK WEB &amp; AI</span></h2><p>Помимо ремонта техники делаем сайты для бизнеса: портфолио, цены, интеграции. Примеры работ — в разделе «Сайты под ключ».</p></div>
  <div class="webai-grid">
'''
for i, (slug, h, p) in enumerate(WEBAI_SHORT):
    body += '''
    <a class="wcard reveal" %s href="webai.html">
      <img src="assets/webai/%s.webp" alt="%s — пример работы LSK WEB &amp; AI" loading="lazy" decoding="async">
      <span class="cap"><b>%s</b><span>%s · смотреть портфолио →</span></span>
    </a>''' % ('data-delay="%d"' % (i+1) if i else '', slug, h, h, p)
body += '''
  </div>
  <p style="margin-top:1.6rem"><a class="btn btn-ghost" href="webai.html">Смотреть портфолио →</a></p>
</div></section>
'''

body += cta(heading='Сломалось? Не работает? Собираете новый ПК?',
                   text='Оставьте заявку или напишите в Telegram — ответим и подскажем, с чего начать.',
                   phone=PHONE_RAW)

page('index.html', 'home',
     'LSK HOME PC — ремонт компьютеров, ноутбуков и сборка ПК · Лиски',
     'Ремонт компьютеров, ноутбуков и консолей в Лисках: диагностика от 900 ₽, чистка с термопастой, сборка ПК под задачу. Рейтинг 5,0 — 87 отзывов.',
     body,
     bg=True)

# ============================================================ УСЛУГИ
SERV = [
    ('monitor','Ремонт компьютеров','remont-05',
     'Не включается, выключается под нагрузкой, тормозит или издают странные шумы — diagnостируем и ремонтируем. Заменяем неисправные узлы, восстанавливаем работоспособность системы.',
     ['Диагностика с объяснением причины','Ремонт на месте в мастерской','Гарантия на выполненные работы']),
    ('laptop','Ремонт ноутбуков','razbor-laptota',
     'Ноутбук не заряжается, перегревается, нет изображения или шумит вентилятор? Ремонтируем матрицы и разъёмы, чистим систему охлаждения, меняем термопасту и прокладки.',
     ['Подбор совместимых деталей','Чистка системы охлаждения','Возможен выезд']),
    ('gamepad','Игровые ПК и консоли','sborka-04',
     'Полная диагностика игровых систем под нагрузкой: температуры, стресс-тесты, видеокарта. Ремонт и настройка игровых ПК, обслуживание консолей.',
     ['Стресс-тест перед выдачей','Настройка бустов и стабильности','Понятный отчёт по температурам']),
    ('search','Диагностика','diagnostika-03',
     'Перед ремонтом всегда — честная диагностика. Находим точную причину неисправности, а не «меняем всё подряд». От 900 ₽.',
     ['Причина до начала работ','Смета согласуется заранее','Диагностика под нагрузкой']),
    ('fan','Чистка и обслуживание','chystka-ventilyatora',
     'Полная чистка от пыли, замена термопасты и термопрокладок. Компьютер перестаёт шуметь и троттлит — temperatures в норме.',
     ['Термопаста премиум-класса','Чистка кулеров и фильтров','Проверка температур до и после']),
    ('build','Сборка ПК под задачу','sborka-02',
     'Собираем игровые и рабочие компьютеры под ваш бюджет. Подбираем комплектующие, аккуратная сборка, укладка кабелей и тест.',
     ['Подбор без лишних переплат','Аккуратная укладка кабелей','Тестирование на стабильность']),
    ('chip','Апгрейд и модернизация','disk',
     'Добавьте SSD, памяти или видеокарту — компьютер снова быстрый. Подскажем, что даст максимум эффекта за минимальные деньги.',
     ['Анализ узкого места системы','Подбор оптимальной докупки','Перенос данных и настройка']),
    ('disk','Восстановление данных','pyld-do',
     'Логическое восстановление данных, замена накопителя с переносом информации. Поможем вернуть фото, документы и проекты.',
     ['Оценка шансов до работ','Бережная работа с дисками','Перенос данных на новый диск']),
    ('truck','Выезд к клиенту','truck',
     'Часть работ выполняем у вас дома: выездная диагностика, ремонт ноутбуков, настройка техники. Уточняйте при заявке.',
     ['Диагностика на месте','Ремонт по договорённости','Настройка дома или в офисе']),
]
body = '''
<section class="hero" style="padding-top:5rem">
  <div class="wrap hero-inner">
    <p class="kicker">Услуги</p>
    <h1>Все услуги — <span class="accent">честно и по делу</span></h1>
    <p class="sub">От срочного ремонта до сборки ПК под задачу. Цена известна до начала работ, ничего лишнего не навязываем.</p>
  </div>
  <div class="hero-visual" aria-hidden="true"><img src="assets/hero/rear_view.webp" alt="" loading="lazy"></div>
</section>
<section class="section section-tight">
<div class="wrap"><div class="grid grid-2">
'''
for i, (icname, h, img, desc, adv) in enumerate(SERV):
    body += '''
  <article class="card reveal" %s>
    <span class="ico">%s</span>
    <h3>%s</h3>
    <p>%s</p>
    <ul style="margin:.9rem 0;list-style:none;display:flex;flex-direction:column;gap:.35rem">
''' % ('data-delay="%d"' % (i % 2) if i else '', ic(icname), h, desc)
    for a in adv:
        body += '      <li style="font-size:.9rem;color:#A5A8A8">— %s</li>\n' % a
    body += '''    </ul>
    <span class="price-tag">Оставить заявку →</span>
  </article>''' if False else ''
# (переписываем проще — см. ниже)
body = '''
<section class="hero" style="padding-top:5rem">
  <div class="wrap hero-inner">
    <p class="kicker">Услуги</p>
    <h1>Все услуги — <span class="accent">честно и по делу</span></h1>
    <p class="sub">От срочного ремонта до сборки ПК под задачу. Цена известна до начала работ, ничего лишнего не навязываем.</p>
  </div>
  <div class="hero-visual" aria-hidden="true"><img src="assets/hero/rear_view.webp" alt="" loading="lazy"></div>
</section>
<section class="section section-tight">
<div class="wrap"><div class="grid grid-2">'''.replace('x','')
for i, (icname, h, img, desc, adv) in enumerate(SERV):
    body += '''
  <article class="card reveal" %s id="svc-%d">
    <span class="ico">%s</span>
    <h3>%s</h3>
    <p>%s</p>
    <ul style="margin:.9rem 0 1.1rem;list-style:none;display:flex;flex-direction:column;gap:.4rem">
%s
    </ul>
    <a class="price-tag" href="contacts.html#form">Оставить заявку →</a>
  </article>''' % (
        'data-delay="%d"' % (i % 2) if i else '', i, ic(icname), h, desc,
        '\n'.join('      <li style="font-size:.9rem;color:#A5A8A8">— %s</li>' % a for a in adv))
body += '''
</div></div></section>'''

# прайс-таблица (реальные цены существующего сайта)
PRICE_ROWS = [
    ('Диагностика под нагрузкой','от 900 ₽'),
    ('Чистка ПК + термопаста','от 1 440 ₽'),
    ('Чистка ноутбука + термопаста','от 1 620 ₽'),
    ('Установка Windows + драйверы','от 990 ₽'),
    ('Замена блока питания (работа)','от 1 080 ₽'),
    ('Сборка ПК под заказ (работа)','от 3 150 ₽'),
    ('Восстановление данных, логическое','от 2 250 ₽'),
    ('Замена накопителя + перенос данных','от 900 ₽'),
]
body += '''
<section class="section" id="prices"><div class="wrap">
  <div class="sec-head"><p class="kicker">Цены</p><h2>Стоимость работ</h2><p>Базовые позиции. Точную цену называем после диагностики — она не меняется задним числом.</p></div>
  <div style="overflow-x:auto">
    <table style="width:100%;border-collapse:collapse;min-width:520px">
      <thead><tr style="text-align:left;color:#7D8181;font-size:.8rem;text-transform:uppercase;letter-spacing:.08em"><th style="padding:.9rem 1.1rem;border-bottom:1px solid rgba(240,240,238,.10)">Работа</th><th style="padding:.9rem 1.1rem;border-bottom:1px solid rgba(240,240,238,.10)">Цена у нас</th></tr></thead>
      <tbody>
'''
for w_, p_ in PRICE_ROWS:
    body += '        <tr><td style="padding:.85rem 1.1rem;border-bottom:1px solid rgba(240,240,238,.06)">%s</td><td style="padding:.85rem 1.1rem;border-bottom:1px solid rgba(240,240,238,.06);color:#D98232;font-weight:700;white-space:nowrap">%s</td></tr>\n' % (w_, p_)
body += '''
      </tbody>
    </table>
  </div>
</div></section>
'''

body += cta(heading='Не нашли нужную услугу?', text='Опишите проблему — подскажем, как решить, без лишних работ.', phone=PHONE_RAW)
page('services.html', 'services',
     'Услуги и цены — LSK HOME PC: ремонт, чистка, сборка ПК · Лиски',
     'Ремонт компьютеров и ноутбуков, диагностика от 900 ₽, чистка с термопастой от 1440 ₽, сборка ПК от 3150 ₽, восстановление данных. Цены в Лисках.',
     body,
     bg=True)

# ============================================================ ПРИМЕРЫ РАБОТ
GALLERY = [  # (файл без расширения, категория, подпись)
    ('remont-01','Ремонт','Мастерская в работе'),
    ('remont-05','Ремонт','Разбор системы охлаждения'),
    ('remont-12','Ремонт','Восстановление после repairs'),
    ('diagnostika-03','Диагностика','Проверка на стенде'),
    ('diagnostika-07','Диагностика','Замеры под нагрузкой'),
    ('sborka-02','Сборка','Аккуратная укладка кабелей'),
    ('sborka-09','Сборка','Чистая сборка в тёмном корпусе'),
    ('sborka-14','Сборка','Готовая система к выдаче'),
    ('remont-18','Ремонт','Пайка и замена элементов'),
    ('diagnostika-05','Диагностика','Осмотр материнской платы'),
]
builtin = [('01-sborka-belyj-korpuss','Сборка','Белый корпус — готовая сборка'),
           ('10-kontrol-temperatury','Диагностика','Контроль температур под нагрузкой'),
           ('23-remont-videokarty','Ремонт','Ремонт видеокарты'),
           ('17-termopasta-macro','Обслуживание','Термопаста крупным планом')]
body = '''
<section class="hero" style="padding-top:5rem;padding-bottom:2.5rem">
  <div class="wrap hero-inner">
    <p class="kicker">Примеры работ</p>
    <h1>Работы из нашей мастерской — <span class="accent">все реальные</span></h1>
    <p class="sub">Сборки, ремонты, диагностики. Каждый снимок сделан у нас в Лисках. Никаких стоковых картинок.</p>
  </div>
</section>
<section class="section" style="padding-top:1rem">
<div class="wrap">
  <div class="filters">
    <button class="filter on" data-cat="all" type="button">Все работы</button>
    <button class="filter" data-cat="Сборка" type="button">Сборка</button>
    <button class="filter" data-cat="Ремонт" type="button">Ремонт</button>
    <button class="filter" data-cat="Диагностика" type="button">Диагностика</button>
    <button class="filter" data-cat="Обслуживание" type="button">Обслуживание</button>
  </div>
  <div class="shots">
'''
def shot(imgsrc, cat, cap, alt):
    return ('\n    <button class="shot reveal" data-cat="%s" data-title="%s" type="button" aria-label="Увеличить: %s">\n      <img src="%s" alt="%s" loading="lazy" decoding="async">\n      <span class="cap"><b>%s</b><span>%s</span></span>\n    </button>' % (cat, cap, cat, imgsrc, alt, cap, 'Лиски · LSK HOME PC'))
for i, (slug, cat, cap) in enumerate(builtin):
    body += shot('assets/works/%s.webp' % slug, cat, cap, '%s — LSK HOME PC, работа из мастерской в Лисках' % cap)
for f, cat, cap in GALLERY[:8]:
    # используем thumbs (лёгкие) как превью
    body += shot('assets/thumbs/%s.webp' % f, cat, cap, '%s — фото LSK HOME PC' % cap)
# новые реальные фото сборок и диагностики (папка New → assets/gallery-real)
NEW_REALS = [
    ('white-rgb-build','Сборка','Белая сборка с RGB-подсветкой'),
    ('purple-gaming-rig','Сборка','Игровой ПК с фиолетовой подсветкой'),
    ('race-game-yellow','Сборка','Проверка производительности в играх'),
    ('thumbs-up-work','Обслуживание','Готовая работа — довольный клиент'),
    ('furmark-stress-test','Диагностика','Стресс-тест под нагрузкой (FurMark)'),
    ('gpu-closeup','Ремонт','Крупный план видеокарты после диагностики'),
    ('rgb-gpu-detail','Сборка','Детали сборки: видеокарта с RGB'),
    ('fan-blade-close','Обслуживание','Вентиляторы после чистки'),
    ('white-case-setup','Сборка','Стенд в белом корпусе'),
]
for slug, cat, cap in NEW_REALS:
    body += shot('assets/gallery-real/%s.webp' % slug, cat, cap, '%s — фото LSK HOME PC' % cap)
body += '''
  </div>
</div></section>
<div class="lb" id="lb" role="dialog" aria-label="Просмотр фотографии">
  <button class="close" type="button" aria-label="Закрыть">✕</button>
  <img src="" alt="">
  <p class="cap"></p>
</div>
'''
body += cta(heading='Хотите такую же сборку или ремонт?', text='Расскажите задачу — подберём решение и посчитаем заранее.', phone=PHONE_RAW)
page('works.html', 'works',
     'Примеры работ — сборки, ремонты и диагностики · LSK HOME PC, Лиски',
     'Реальные фотографии работ LSK HOME PC: сборки ПК, ремонт ноутбуков и видеокарт, диагностика под нагрузкой. Мастерская в Лисках.',
     body,
     bg=True)

# ============================================================ СБОРКА ПК
BUILD_KINDS = [
    ('build','Игровые компьютеры','Для игр в максимальных настройках: подбираем процессор и видеокарту под разрешение монитора, следим за балансом системы.','sborka-04'),
    ('chip','Рабочие станции','Компьютеры для работы с графикой, кодом и данными: тишина, стабильность и запас по памяти.','sborka-09'),
    ('search','Подбор комплектующих','Составим сборку под ваш бюджет и задачи. Объясним, куда вложить деньги, а на чём не переплачивать.','diagnostika-05'),
    ('fan','Модернизация','Апгрейд действующего ПК: SSD, память, охлаждение — чтобы система снова радовала скоростью.','disk'),
]
body = '''
<section class="hero" style="padding-top:5rem">
  <div class="wrap hero-inner">
    <p class="kicker">Сборка ПК</p>
    <h1>Компьютеры, собранные <span class="accent">под задачу</span></h1>
    <p class="sub">Игровые системы и рабочие станции без лишних переплат. Подбираем комплектующие под ваш бюджет, аккуратная сборка и тест перед выдачей.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="contacts.html#form">Подобрать компьютер</a>
      <a class="btn btn-ghost" href="#kinds">Что собираем</a>
    </div>
  </div>
  <div class="hero-visual" aria-hidden="true"><img src="assets/hero/tower_front.webp" alt="" loading="lazy"></div>
</section>
<section class="section section-tight" id="kinds"><div class="wrap">
  <div class="sec-head"><p class="kicker">Направления</p><h2>Какие сборки делаем</h2></div>
  <div class="grid grid-2">
'''
for i, (icname, h, p, img) in enumerate(BUILD_KINDS):
    body += '''
    <article class="card reveal" %s>
      <span class="ico">%s</span>
      <h3>%s</h3><p>%s</p>
    </article>''' % ('data-delay="%d"' % (i+1) if i else '', ic(icname), h, p)
body += '''
  </div>
</div></section>
<section class="section" id="build-works"><div class="wrap">
  <div class="sec-head"><p class="kicker">Наши сборки</p><h2>Реальные сборки из мастерской</h2><p>Корпуса, кабели, охлаждение — всё как на фото.</p></div>
  <div class="shots">
'''
builds = [('01-sborka-belyj-korpuss','Сборка в белом корпусе'),('03-sborka-chernyj','Чёрный корпус'),
          ('04-sborka-rgb','Игровая сборка'),('12-vnutri-sborki','Внутренний вид сборки'),
          ('05-proekt-belyj-korpuss','Проект в белом корпусе'),('26-sistema-okhlazhdeniya','Система охлаждения')]
for i, (slug, cap) in enumerate(builds):
    body += shot('assets/works/%s.webp' % slug, 'Сборка', cap, '%s — сборка LSK HOME PC' % cap)
NEW_BUILDS = [
    ('white-rgb-build','Белая сборка с RGB'),
    ('purple-gaming-rig','Фиолетовый игровой ПК'),
    ('race-game-yellow','Проверка в играх'),
    ('thumbs-up-work','Сдали клиенту — довольен'),
    ('white-case-setup','Стенд в белом корпусе'),
]
for slug, cap in NEW_BUILDS:
    body += shot('assets/gallery-real/%s.webp' % slug, 'Сборка', cap, '%s — сборка LSK HOME PC' % cap)
body += '''
  </div>
</div></section>
'''

BUILD_STEPS = [
    ('Задача и бюджет','Расскажите, для чего компьютер и сколько готовы потратить.'),
    ('Подбор','Предлагаем комплектующие с объяснением: что даёт каждый элемент.'),
    ('Сборка и тест','Собираем, укладываем кабели, гоняем стресс-тесты до выдачи.'),
]
body += '''
<section class="section" id="build-steps"><div class="wrap">
  <div class="sec-head"><p class="kicker">Как заказать</p><h2>Три шага до нового компьютера</h2></div>
  <div class="steps cols-3">
'''
for i, (h, p) in enumerate(BUILD_STEPS):
    body += '\n    <div class="step reveal" %s><span class="num">0%d</span><h3>%s</h3><p>%s</p></div>' % ('data-delay="%d"' % i if i else '', i+1, h, p)
body += '''
  </div>
</div></section>
'''
body += cta(heading='Соберём компьютер под ваш бюджет', text='Напишите задачу — посчитаем варианты сборки и подскажем, где экономить не стоит.', phone=PHONE_RAW)
page('assembly.html', 'assembly',
     'Сборка компьютеров и ПК в Лисках — LSK HOME PC',
     'Сборка игровых и рабочих ПК под задачу: подбор комплектующих, аккуратная сборка, тест под нагрузкой. Сборка от 3150 ₽ (работа) в Лисках.',
     body,
     bg=True)

# ============================================================ О СЕРВИСЕ
body = '''
<section class="hero" style="padding-top:5rem">
  <div class="wrap hero-inner">
    <p class="kicker">О сервисе</p>
    <h1>Мастерская, где технику чинят <span class="accent">аккуратно</span></h1>
    <p class="sub">LSK HOME PC — компьютерный сервис в Лисках. Мы любим разбираться в железе и объясняем клиенту каждый шаг: от диагностики до выдачи устройства.</p>
  </div>
  <div class="hero-visual" aria-hidden="true"><img src="assets/brand/render-closeup-clean.webp" alt="" loading="lazy"></div>
</section>
<section class="section section-tight"><div class="wrap">
  <div class="grid grid-2">
'''
ABOUT = [
    ('search','Диагностика во всём серьёзе','Не гадаем, а тестируем: смотрим логи, температуры, поведение под нагрузкой. Причина故障 называется клиенту до начала ремонта.'),
    ('heart','Внимание к деталям','Чистая сборка, аккуратная укладка кабелей, правильно нанесённая термопаста — мелочи, из которых складывается долгая жизнь техники.'),
    ('shield','Честные сметы','Цена согласуется до работ. Если что-то можно не делать — скажем об этом прямо.'),
    ('chip','Индивидуальные решения','У всех разные задачи: кому-то нужен тихий рабочий ПК, кому-то — игровая система за разумные деньги. Мы подбираем под вас.'),
]
for i, (icname, h, p) in enumerate(ABOUT):
    p = p.replace('故障', '')
    body += '''
    <div class="adv reveal" %s>
      <span class="tick">%s</span>
      <div><h3>%s</h3><p>%s</p></div>
    </div>''' % ('data-delay="%d"' % (i+1) if i else '', ic(icname), h, p)
body += '''
  </div>
</div></section>
'''

WHY_US = [
    'Проверяем систему под нагрузкой перед выдачей',
    'Отправляем фотографии результата в мессенджер',
    'Объясняем, что чинили и что стоит делать дальше',
    'Не навязываем работы, которые не нужны',
]
body += '''
<section class="section" id="approach"><div class="wrap">
  <div class="sec-head"><p class="kicker">Подход</p><h2>Как мы к этому подошли сами</h2></div>
  <div class="grid grid-2" style="max-width:840px;margin-inline:auto">
'''
for i, t in enumerate(WHY_US):
    body += '''
    <div class="adv reveal" %s><span class="tick">@I:check@</span><p>%s</p></div>''' % ('data-delay="%d"' % (i+1) if i else '', t)
body += '''
  </div>
</div></section>
'''
body += cta(heading='Приезжайте на диагностику', text='Лиски, ул. Титова, 17 — или напишите в Telegram и расскажите о проблеме.', phone=PHONE_RAW)
page('about.html', 'about',
     'О сервисе LSK HOME PC — мастерская в Лисках',
     'Компьютерный сервис в Лисках: честная диагностика, аккуратные работы, понятные сметы и проверка техники под нагрузкой перед выдачей.',
     body,
     bg=True)

# ============================================================ ОТЗЫВЫ
REVIEWS = [
    ('Отличный сервис! Обратились с проблемой — компьютер не включался. Сделали быстро, цена адекватная, ничего лишнего не накручивали. Мастер вежливый, на все вопросы ответил. Рекомендую!','Елена Попова','11 ноября · Windows/Office'),
    ('Ответственный исполнитель, всё чётко: созвонились, договорились о ремонте. Привёз и забрал в тот же день. Всё оперативно и по приемлемой цене! Рекомендую!','Andrei','9 сентября · Windows/Office'),
    ('Обратились к мастеру Михаилу с проблемой в ноутбуке. Он оперативно провёл диагностику и качественно выполнил ремонт. Благодарна за работу!','Людмила','17 июня · ноутбук · выезд'),
    ('Всё прошло отлично, быстро и качественные.','Денис','26 июля · Windows/Office'),
    ('Спасибо, все выполнено качественно.','Наталья','7 ноября · Windows/Office'),
    ('Спасибо огромное, всё супер! 👌','Екатерина','20 августа · Windows/Office'),
]
body = '''
<section class="hero" style="padding-top:5rem;padding-bottom:2.8rem">
  <div class="wrap hero-inner">
    <p class="kicker">Отзывы</p>
    <h1>Рейтинг <span class="accent">5,0</span> — 87 отзывов на Авито</h1>
    <p class="sub">Все отзывы реальные, собраны с профиля «LSK-Home PC». Ниже — цитаты клиентов.</p>
  </div>
</section>
<section class="section" style="padding-top:0"><div class="wrap">
  <div class="grid grid-3" style="align-items:start">
    <div class="rating-panel reveal">
      <div class="big">5,0</div>
      <div class="stars">★★★★★</div>
      <p class="count">87 отзывов на Авито · профиль «LSK-Home PC»</p>
      <a href="%s" target="_blank" rel="noopener">Читать все отзывы на Авито →</a>
    </div>''' % AVITO
for i, (q, name, date) in enumerate(REVIEWS):
    body += '''
    <article class="review reveal" %s>
      <div class="stars">★★★★★</div>
      <p>%s</p>
      <div class="who"><b>%s</b><span>%s<br>Авито · LSK-Home PC</span></div>
    </article>''' % ('data-delay="%d"' % (i+1) if i else '', q, name, date)
body += '''
  </div>
</div></section>
<section class="section"><div class="wrap">
  <div class="cta reveal">
    <h2>Хотите оставить свой отзыв?</h2>
    <p>Напишите его на Авито в нашем профиле или直接在 Telegram — мы будем благодарны.</p>
    <div class="actions">
      <a class="btn btn-primary" href="%s" target="_blank" rel="noopener">Оставить отзыв на Авито</a>
      <a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">Написать в Telegram</a>
    </div>
  </div>
</div></section>''' % (AVITO, TG)
body = body.replace('прямой','').replace('直接在 ','')
page('reviews.html', 'reviews',
     'Отзывы клиентов — LSK HOME PC · рейтинг 5,0 на Авито',
     'Реальные отзывы клиентов LSK HOME PC из Авито: рейтинг 5,0 из 87 отзывов. Ремонт компьютеров, ноутбуков и сборка ПК в Лисках.',
     body,
     bg=True)

# ============================================================ КОНТАКТЫ
body = '''
<section class="hero" style="padding-top:5rem;padding-bottom:2rem">
  <div class="wrap hero-inner">
    <p class="kicker">Контакты</p>
    <h1>Давайте <span class="accent">обсудим</span> вашу задачу</h1>
    <p class="sub">Позвоните, напишите в Telegram или оставьте заявку — ответим и подскажем, с чего начать.</p>
  </div>
</section>
<section class="section" style="padding-top:0"><div class="wrap contact-grid">
  <div>
    <div class="info-row reveal">
      <span class="ico">%s</span>
      <div><b>Телефон / WhatsApp</b><a href="%s">%s</a></div>
    </div>
    <div class="info-row reveal" data-delay="1">
      <span class="ico">%s</span>
      <div><b>Telegram</b><a href="%s" target="_blank" rel="noopener">@lsk_pc — написать в чат</a></div>
    </div>
    <div class="info-row reveal" data-delay="2">
      <span class="ico">%s</span>
      <div><b>Адрес мастерской</b><span>Лиски, ул. Титова, 17</span></div>
    </div>
    <div class="info-row reveal" data-delay="3">
      <span class="ico">%s</span>
      <div><b>Выезд к клиенту</b><span>Диагностика и ремонт на месте — по договорённости</span></div>
    </div>
    <div class="info-row reveal" data-delay="4">
      <span class="ico">%s</span>
      <div><b>Профили</b><a href="%s" target="_blank" rel="noopener">Вконтакте</a> · <a href="%s" target="_blank" rel="noopener">Авито: отзывы и прайс</a></div>
    </div>
''' % (ic('phone'), PHONE_HREF, PHONE_RAW,       ic('telegram'), TG,       ic('pin'),       ic('truck'),       ic('tool'), VK, AVITO)
body += '''
    <div class="qr-box reveal" data-delay="5">
      <img src="assets/brand/qr-telegram.png" alt="QR-код для перехода в Telegram LSK HOME PC" width="180" height="180" loading="lazy">
      <p>Telegram: @lsk_pc</p>
    </div>
  </div>
</div>
</section>
'''

body += FORM.format(heading='Оставьте заявку', leaddesc='Заполните форму — ответим в мессенджер или позвоним. Чем точнее опишете проблему, тем быстрее поможем.')
page('contacts.html', 'contacts',
     'Контакты — LSK HOME PC, Лиски · +7 908 133-87-06',
     'Свяжитесь с LSK HOME PC: телефон и WhatsApp +7 908 133-87-06, Telegram @lsk_pc. Мастерская в Лисках, ул. Титова, 17. Выезд к клиенту.',
     body,
     bg=True)

# ============================================================ САЙТЫ ПОД КЛЮЧ (LSK WEB & AI)
WEBAI_ITEMS = [
    ('webai-cover','Сайты под ключ','Полный цикл: дизайн, тексты, публикация. Под ключ и с админкой.',True),
    ('auto-master','Автосервисы','Каталог услуг, запись онлайн и прайс — клиент звонит в один клик.',False),
    ('online-store','Интернет-магазины','Витрина товаров, корзина и заказ. Товароучёт подключим позже.',False),
    ('cafe-site','Сайты для кафе и услуг','Меню, атмосфера, отзывы — то, что продаёт заведение.',False),
    ('ai-content','ИИ-контент и автоматизация','Генерация фото и текстов для соцсетей, чат-боты для ответов клиентам.',False),
]
body = '''
<section class="hero" style="padding-top:5rem;padding-bottom:2.5rem">
  <div class="wrap hero-inner">
    <p class="kicker">Цифровые решения · LSK WEB &amp; AI</p>
    <h1>Сайты под ключ — <span class="accent">технологии должны работать</span></h1>
    <p class="sub">Делаем сайты для бизнеса: автосервисы, магазины, кафе. Дизайн, тексты, публикация и ИИ-контент для соцсетей — всё под ключ, в Лисках.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="#works">Смотреть примеры</a>
      <a class="btn btn-ghost" href="contacts.html#form">Обсудить проект</a>
    </div>
  </div>
</section>
<section class="section" id="works"><div class="wrap">
  <div class="sec-head"><p class="kicker">Портфолио</p><h2>Примеры работ WEB &amp; AI</h2><p>Каждый проект — под задачу клиента. Обсудим ваш бесплатно.</p></div>
  <div class="webai-grid">
'''
for i, (slug, h, p, wide) in enumerate(WEBAI_ITEMS):
    body += '''
    <a class="wcard reveal%s" href="contacts.html#form" %s>
      <img src="assets/webai/%s.webp" alt="%s — пример работы LSK WEB &amp; AI" loading="lazy" decoding="async">
      <span class="cap"><b>%s</b><span>%s · обсудить проект →</span></span>
    </a>''' % (' wide' if wide else '', 'data-delay="%d"' % ((i+1) % 5) if i else '', slug, h, h, p)
body += '''
  </div>
</div></section>
'''
body += cta(heading='Нужен сайт или ИИ-контент?', text='Расскажите о бизнесе — посчитаем проект и покажем примеры по вашей нише.', phone=PHONE_RAW)
page('webai.html', 'webai',
     'Сайты под ключ и ИИ-контент — LSK WEB & AI · Лиски',
     'Создание сайтов для бизнеса в Лисках: автосервисы, магазины, кафе. Сайты под ключ, ИИ-генерация контента, автоматизация. От LSK HOME PC.',
     body,
     bg=True)

# ============================================================ SITEMAP + ROBOTS
urls = [''] + [f for f, _ in NAV[1:]]
sitemap = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
'''
for u in urls:
    sitemap += '  <url><loc>%s%s</loc><priority>0.8</priority></url>\n' % (SITE_URL, u)
sitemap += '</urlset>'
open(os.path.join(SITE, 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap)

robots = '''User-agent: *
Allow: /
Disallow: /build.py

Sitemap: %s sitemap.xml'''.replace('%s', SITE_URL)
open(os.path.join(SITE, 'robots.txt'), 'w', encoding='utf-8').write(robots)
print('sitemap + robots ok')
print('DONE — all pages written to', SITE)
