# -*- coding: utf-8 -*-
"""Библиотека секций прототипа МСГ. Каждая функция = одна секция; список секций библиотеки — SECTIONS в design/library/page.py."""
import re
from urllib.parse import quote


def I(name, mod=''):
    """Иконка Google Material Symbols, стиль Sharp (шрифт подключён в build.py): I('build') → <i class="ms" data-i="build">: имя в атрибуте, глиф рисует ::before (имя не попадает в текст страницы).
    Имена — fonts.google.com/icons. mod: 'fill' — залитая (звёзды, play), 'b' — толще (к жирному тексту), можно 'fill b'."""
    cls = ''.join(' ms-' + m for m in mod.split())
    return '<i class="ms%s" data-i="%s" aria-hidden="true"></i>' % (cls, name)


PHONE = '+7 804 700-02-24'
PHONE_TEL = '+78047000224'
PARTNER_MAIL = 'service@msgrf.ru'  # партнёрам и исполнителям клиент просил указывать только её
WORK_HOURS = 'по будням с 9:00 до 18:00 по Москве'  # часы офиса от клиента; будни и часовой пояс демо


# внутреннее имя страницы → папка в design/
FOLDERS = {'home': 'home', 'services': 'our-services', 'realty': 'real-estate', 'home-service': 'home-service', 'checkup': 'checkup',
           'acceptance': 'acceptance', 'appraisal': 'appraisal', 'blocks': 'library', 'components': 'components', 'consent': 'consent',
           'privacy': 'privacy', 'stub': 'stub',
           # сервисы для авто и для жизни
           'auto': 'auto', 'roadside': 'roadside', 'lawyer': 'auto-lawyer', 'mechanic': 'auto-mechanic', 'commissioner': 'accident-commissioner',
           'drive': 'drive-benefit', 'tires': 'tires-wheels',
           'life': 'life', 'fin': 'financial-defender', 'multi': 'multi-protection', 'expert': 'personal-expert', 'legal': 'legal',
           # клиентам, партнёрам, информация, акции
           'howto': 'how-to-get', 'faq': 'faq', 'sales': 'sales-partner', 'contractor': 'contractor',
           'contacts': 'contacts', 'docs': 'legal-info', 'about': 'about', 'news': 'news', 'article': 'article',
           'promo': 'promo', 'offer': 'promo-article', 'lab': 'lab'}


def L(name, anchor=''):
    """Ссылка на страницу дизайна: каждая страница лежит в своей папке design/<папка>/index.html."""
    if '#' in name:  # 'tires#tirefit' — страница и якорь одной строкой
        name, anchor = name.split('#')
    return '../%s/index.html' % FOLDERS[name] + (('#' + anchor) if anchor else '')


# какие дополнительные поля нужны в заявке на сервис (см. EXTRA_FIELDS)
SERVICE_FIELDS = {'Домовой сервис': ['city'], 'Чекап недвижимости': ['city'], 'Приёмка от застройщика': ['city', 'area', 'keys'],
                  'Оценка недвижимости': ['city', 'bank'], 'Техпомощь на дороге': ['city'], 'Аварийный комиссар': ['city'], 'Рули с выгодой': ['city'],
                  'Гарантия на шины и диски': ['city'], 'Шиномонтаж': ['city']}


def M(tab='buy', service=None, tariff=None, fields=None, promo=None, who=None):
    """Кнопка открывает окно заявки. tab: buy, cert, partner или ask (форма вопроса). Заголовок окна берётся из текста кнопки.
    fields — дополнительные поля; по умолчанию для заявки на сервис берутся из SERVICE_FIELDS. promo — название акции, оно попадает в заявку.
    who — какая заявка открыта на вкладке «Партнёрство»: sales (продавать) или contractor (выполнять услуги)."""
    a = ' data-modal data-modal-tab="%s"' % tab
    if fields is None:
        fields = SERVICE_FIELDS.get(service, []) if tab == 'buy' else []
    if fields:
        a += ' data-modal-fields="%s"' % ' '.join(fields)
    if service:
        a += ' data-modal-service="%s"' % service
    if tariff:
        a += ' data-modal-tariff="%s"' % tariff
    if promo:
        a += ' data-modal-promo="%s"' % promo
    if who:
        a += ' data-modal-who="%s"' % who
    return a


_SUB_RE = re.compile(r'(<p class="(?:lead|muted)[^"]*"[^>]*>|</h[1-6]>\s*<p(?: [^>]*)?>)(.*?)(</p>)', re.S)


def no_dot(html):
    """Правило: подзаголовок из одного предложения — без точки в конце. Подзаголовок — это p.lead, p.muted
    и любой абзац сразу после заголовка (h1–h6). Применяется при сборке ко всему HTML;
    если в тексте несколько предложений, точки остаются."""
    def fix(m):
        inner = m.group(2).rstrip()
        text = re.sub(r'<[^>]+>', '', inner)
        if inner.endswith('.') and not inner.endswith('..') and not re.search(r'[.!?…]\s+\S', text[:-1]):
            inner = inner[:-1]
        return m.group(1) + inner + m.group(3)
    return _SUB_RE.sub(fix, html)


def ph(label, ratio='16x9', cls='', kind='Изображение', src=None, eager=False):
    """Место под изображение. Без src — заглушка: только фон, без подписи; src — файл картинки (заполняет место, лишнее обрезается).
    Что изображено — в aria-label. eager — грузить сразу (первый экран), остальные — при прокрутке."""
    r = (' r-' + ratio) if ratio else ''
    pic = '<img src="%s" alt=""%s decoding="async">' % (src, ' fetchpriority="high"' if eager else ' loading="lazy"') if src else ''
    return '<div class="ph%s %s" role="img" aria-label="%s: %s">%s</div>' % (r, cls, kind, label.replace('"', '&quot;'), pic)


def pat(kind='m', cls=''):
    """Фирменный паттерн слоем (09-brand.css): m — крупная М; realty, auto, life — рисунки карточек направлений (разные, в одной сетке).
    Место и размер задаёт секция, цвет — тема (--pattern). У рисунков направлений внутри слой <i>: он движется при наведении (app.js)."""
    return '<span class="pat pat-%s%s" aria-hidden="true">%s</span>' % (kind, ' ' + cls if cls else '', '' if kind == 'm' else '<i></i>')


def arr():
    """Фирменная стрелка из брендбука. Стоит только в карточках «Все сервисы по направлениям» (решение пользователя 2026-12-22). Не мельче 20px."""
    return '<span class="arr" aria-hidden="true"></span>'


def prompt_box(text, ratio, mini=False):
    """Промпт для генерации на месте картинки (служебное, пока картинки нет): текст прокручивается внутри места под картинку,
    кнопка копирует его целиком. Когда картинка готова, поле prompt у карточки или hero убрать.
    mini — картинка уже стоит, но её заменят: виден маленький ярлык «Промпт», текст открывается по нажатию."""
    q = text.replace('&', '&amp;').replace('"', '&quot;')
    if mini:
        return '<details class="prompt-mini"><summary>Промпт</summary>%s</details>' % prompt_box(text, ratio)
    return ('<div class="prompt"><p class="prompt-t" tabindex="0">%s</p><div class="prompt-f"><button type="button" data-copy="%s">'
            '<span>Скопировать</span></button><span>Промпт, %s</span></div></div>' % (text, q, ratio))


def prompt_switch():
    """Кнопка внизу экрана: спрятать или показать все промпты (app.js; ?prompts=0 — сразу без них)."""
    return '<button type="button" class="prompt-sw" data-prompts aria-pressed="true">Скрыть промпты</button>'


def head(title, lead=None, kicker=None, right=None, tag='h2'):
    k = '<p class="kicker">%s</p>' % kicker if kicker else ''
    l = '<p class="lead">%s</p>' % lead if lead else ''
    r = right or ''
    return '<div class="sec-head"><div>%s<%s>%s</%s>%s</div>%s</div>' % (k, tag, title, tag, l, r)


def sec(inner, id=None, alt=False, h=None, deco='', cls=''):
    """alt — фон секции: False или 'light' — серый (основной фон страниц), True или 'white' — белый, 'aqua' — бирюзовый (рядом с серым не ставить), 'blue' — синий, 'night' — тёмно-синий.
    Содержимое подстраивается само: цвета — роли темы (shared/themes.py).
    Синих и тёмных секций на странице не больше двух, кроме футера, и не подряд. deco — слой графики под содержимым (pat()), cls — свой класс секции."""
    theme = alt if alt in ('blue', 'night', 'aqua') else None
    cls = 'sec' + (' ' + cls if cls else '') + (' alt' if alt and alt != 'light' and not theme else '')
    i = ' id="%s"' % id if id else ''
    t = ' data-theme="%s"' % theme if theme else ''
    return '<section class="%s"%s%s>%s<div class="wrap">%s%s</div></section>' % (cls, i, t, deco, h or '', inner)


# раскрытие при первом показе: плашка открывается от левого верхнего угла краем под 45°, за ним выходит текст, карточки по очереди
# (app.js; стили — 03-sections.css для шагов, 09-brand.css для карточек). Включается параметром reveal у секции: у шагов включено на всех страницах, у карточек — только в «Направлениях» (решение пользователя 2026-12-23)
REVEAL = ' data-reveal'


def btn(text, href='#', kind='primary', attrs='', sm=False):
    s = ' btn-sm' if sm else ''
    return '<a class="btn btn-%s%s" href="%s"%s>%s</a>' % (kind, s, href, attrs, text)


def check_list(items, cls='check'):
    return '<ul class="%s">%s</ul>' % (cls, ''.join('<li>%s</li>' % i for i in items))


def slider_nav():
    # пагинация слева, стрелки справа
    return ('<div class="slider-nav"><div class="dots"></div><div class="slider-arrows">'
            '<button class="slider-btn slider-prev" aria-label="Назад">%s</button>'
            '<button class="slider-btn slider-next" aria-label="Вперёд">%s</button></div></div>') % (I('arrow_back', 'b'), I('arrow_forward', 'b'))


def play_btn():
    """Кнопка play на заглушке видео: капсула с иконкой и подписью «Смотреть видео» (Д7б, решение пользователя 2026-12-06);
    после запуска app.js меняет иконку и подпись на «Пауза»."""
    return '<button type="button" class="ph-play">%s<span class="ph-play-t">Смотреть видео</span></button>' % I('play_arrow', 'fill')


# ------------------------------------------------------------------ Hero
def hero_media(label, ratio, video=None, src=None):
    """Медиа hero: изображение-заглушка или видео. video = 'click' (запуск по кнопке play) или 'auto' (автовоспроизведение без звука)."""
    if not video:
        return ph(label, ratio, src=src, eager=True)
    r = (' r-' + ratio) if ratio else ''
    # подписи нет, как у фото; что в ролике — в aria-label
    # автовоспроизведение — картинка для диктора; с кнопкой — группа «Видео: …», внутри настоящая кнопка (Enter и пробел работают сами)
    if video == 'auto':
        return '<div class="ph%s hero-video" data-video="auto" role="img" aria-label="Видео: %s"></div>' % (r, label.replace('"', '&quot;'))
    return ('<div class="ph%s hero-video" data-video="%s" role="group" aria-label="Видео: %s">%s</div>'
            % (r, video, label.replace('"', '&quot;'), play_btn()))


def hero(variant='A', h1='', lead=None, bullets=None, buttons=None, img=None, price=None, video=None, under=None, offer=None,
         bar_buttons=None, price_note=None, prompt=None, src=None, theme=None):
    """theme — фон: white, light, aqua, blue, night (shared/themes.py). У D он под текстом и фото, без него синий; у A и C — у всей секции, без него серый, как страница.
    A — заголовок и подзаголовок слева, список и кнопки справа (строки под кнопками нет), ниже фото по ширине контента;
    C — компактный, без кнопок;
    D — основа секций «Hero Banner» и «Hero Banner с ценой» (на страницах вызывать hero_banner и hero_banner_price, не hero('D')).
    В img пропорция в конце подписи («…, 4:3») не нужна: у A и D она задаётся вариантом."""
    l = '<p class="lead">%s</p>' % lead if lead else ''
    bl = check_list(bullets) if bullets else ''
    # вариант C — компактный, только заголовок и подзаголовок, без кнопок
    bt = '<div class="btns">%s</div>' % ''.join(buttons) if buttons and variant != 'C' else ''
    pic = re.sub(r',\s*\d+:\d+\s*$', '', img or '')
    if variant == 'D':
        # фото 3:2 справа до края экрана, диагональ рисует CSS; на узком экране фото под текстом
        photo = ('<div class="hd-photo" data-theme="%s">%s%s<div class="wrap"><div class="hd-text"><h1>%s</h1>%s%s%s</div></div></div>'
                 % (theme or 'blue', hero_media(pic + ', на всю ширину экрана, главное справа', None, video, src), prompt_box(prompt, '3:2', bool(src)) if prompt else '', h1, l, bl, bt))
        if not (price or under or offer or bar_buttons):
            return '<section class="hero hero-d no-bar">%s</section>' % photo
        pr = ('<div class="hd-price"><span class="caption">%s</span><div class="tariff-price">%s</div></div>' % price) if price else ''
        terms = ''.join('<span class="hero-under">%s</span>' % x for x in (under, offer) if x)
        t = '<div class="hd-terms">%s</div>' % terms if terms else ''
        bb = '<div class="btns">%s</div>' % ''.join(bar_buttons) if bar_buttons else ''
        # в hero короткая сноска, полная (PRICE_NOTE) — у таблицы тарифов и карточек с ценами (Д18); price_note — своя сноска
        note = '<p class="caption hero-note">%s</p>' % (price_note or PRICE_NOTE_SHORT) if price else ''
        return '<section class="hero hero-d">%s<div class="wrap"><div class="hd-bar">%s%s%s</div>%s</div></section>' % (photo, pr, t, bb, note)
    th = ' data-theme="%s"' % theme if theme and theme != 'light' else ''
    u = '<p class="hero-under">%s</p>' % under if under else ''
    body = '<div class="hero-body"><h1>%s</h1>%s%s%s%s</div>' % (h1, l, bl, bt, u)
    if variant == 'A':
        side = bl + bt
        # фото или видео — по ширине контента; без img и video медиа нет (служебные страницы, Д3)
        media = '<div class="wrap ha-media">%s</div>' % hero_media(pic + ', 21:9', '21x9', video) if (img or video) else ''
        return ('<section class="hero hero-a%s"%s><div class="wrap"><div class="ha-top"><div class="ha-titles"><h1>%s</h1>%s</div>%s</div></div>%s</section>'
                % ('' if media else ' no-media', th, h1, l, '<div class="ha-side">%s</div>' % side if side else '', media))
    return '<section class="hero hero-c"%s><div class="wrap">%s</div></section>' % (th, body)


def hero_banner(h1, lead=None, bullets=None, buttons=None, img=None, video=None, prompt=None, src=None, theme='blue'):
    """Секция «Hero Banner»: фото или видео на всю ширину экрана, на нём заголовок, подзаголовок, список
    и кнопки (главная и второстепенная). Подписи под кнопками нет (решение пользователя 2026-12-06). Полосы с ценой нет."""
    return hero('D', h1, lead=lead, bullets=bullets, buttons=buttons, img=img, video=video, prompt=prompt, src=src, theme=theme)


def hero_banner_price(h1, lead=None, bullets=None, img=None, video=None, price=None, desc=None, buttons=None, price_note=None, theme='blue'):
    """Секция «Hero Banner с ценой»: фото или видео на всю ширину экрана с заголовком, подзаголовком и списком, кнопок на фото нет;
    под фото белая полоса: цена (price = (подпись, сумма)), описание стоимости (desc — одно поле: срок, условие, проверка, акция;
    можно в несколько строк через <br>), кнопки (buttons) и короткая сноска о ценах (PRICE_NOTE_SHORT или своя price_note);
    полная сноска PRICE_NOTE — у таблицы тарифов и карточек с ценами на той же странице."""
    return hero('D', h1, lead=lead, bullets=bullets, img=img, video=video, price=price, under=desc,
                bar_buttons=buttons, price_note=price_note, theme=theme)



# ------------------------------------------------------------------ Подменю
def subnav(items, service=None):
    links = ''.join('<a class="sn" href="#%s">%s</a>' % (a, t) for a, t in items)
    return '<nav class="subnav" aria-label="Разделы страницы"><div class="wrap">%s</div></nav>' % links


# ------------------------------------------------------------------ Карточки с изображением
def img_card(c, demo=False, hl=3):
    """Карточка с фото. c — dict; обязательны img и title, остальное по желанию:
    until (срок акции) или date (дата новости), словами, — последней строкой карточки, после заголовка и описания, на фото ничего не пишем (решение пользователя 2026-12-24); topic — рубрика новости: в карточке не выводится (решение пользователя 2026-12-23), по ней работают фильтры img_cards;
    cost — стоимость работ, price — цена с периодом через слэш («5 000 ₽ / на 1 год», «15 000 ₽ / единоразово»), обе над заголовком; desc или text — описание;
    notes = [(заголовок, абзац), ...] — пункты «заголовок и абзац» (рекомендация и риски кейса); button — кнопка внизу;
    href — карточка целиком ссылка; links = [(название, ссылка[, цена]), ...] — ссылки-капсулы под описанием (направление):
    тогда ссылка href только у заголовка, с шевроном. Изображение всегда 3:2, без рамки и заливки у карточки.
    theme — цвет карточки (white, light, aqua, blue, night, deep): заливка, скос у карточки, картинка 3:2 без фона поверх паттерна направления
    (pattern='realty', 'auto' или 'life'); у остальных карточек картинка цельная, с фоном: её загружает клиент, своего цвета и паттерна у карточки нет;
    src — файл картинки (без него заглушка); prompt — промпт для генерации на месте картинки (служебное). Цвет — поле карточки, от места в ряду не зависит.
    hl — уровень заголовка карточки: 3 под заголовком секции, 2 — если у секции заголовка нет (размер всегда как у h3, класс .h3)."""
    ht = 'h3' if hl == 3 else 'h%d class="h3"' % hl
    links = c.get('links')
    cap = c.get('until') or c.get('date') or ''  # дата словами: «1 декабря 2026», «До 31 декабря 2026» (Д6)
    o = '<p class="case-cost"><b>%s</b><span>Стоимость работ</span></p>' % c['cost'] if c.get('cost') else ''
    o += '<span class="price">%s</span>' % c['price'] if c.get('price') else ''
    o += ('<%s><a href="%s">%s%s</a></h%d>' % (ht, c['href'], c['title'], arr() if c.get('theme') else '<span class="arrow"> <i class="ms" data-i="chevron_right" aria-hidden="true"></i></span>', hl)
          if links and c.get('href') else
          # внутри есть кнопка промпта: ссылкой может быть только заголовок, он растянут на всю карточку (.svc-cover)
          '<%s><a class="svc-cover" href="%s">%s</a></h%d>' % (ht, c['href'], c['title'], hl) if c.get('prompt') and c.get('href') else
          '<%s>%s</h%d>' % (ht, c['title'], hl))
    t = c.get('desc') or c.get('text')
    o += '<p class="muted">%s</p>' % t if t else ''
    o += '<p class="svc-links">%s</p>' % ', '.join(
        '<a href="%s">%s%s</a>' % (x[1], x[0], ' <span class="count">%s</span>' % x[2] if len(x) > 2 else '') for x in links) if links else ''
    o += ''.join('<div><h%d class="svc-note">%s</h%d><p>%s</p></div>' % (hl + 1, t, hl + 1, d) for t, d in c.get('notes', []))
    o += '<p class="svc-date">%s</p>' % cap if cap else ''
    o += '<div class="svc-foot">%s</div>' % c['button'] if c.get('button') else ''
    media = '<div class="svc-media">%s%s%s</div>' % (
        pat(c['pattern']) if c.get('pattern') else '', ph(c['img'], '3x2', src=c.get('src')),
        prompt_box(c['prompt'], '3:2', bool(c.get('src'))) if c.get('prompt') else '')
    tag, attr = ('a', ' href="%s"' % c['href']) if c.get('href') and not links and not c.get('prompt') else ('article', '')
    attr += ' data-theme="%s"' % c['theme'] if c.get('theme') else ''
    return '<%s class="svc"%s><div class="svc-in">%s<div class="svc-body">%s</div></div></%s>' % (tag, attr, media, o, tag)


def img_cards(items, h=None, id=None, alt=False, note=None, demo=False, pages=None, filter=False, reveal=False, tease=False):
    """Секция «Карточки с фото»: сервисы, направления, акции, новости, кейсы. Состав и вид карточки — в img_card.
    Карточка всегда вертикальная. Сколько в ряду (до четырёх), решает ширина секции, ряды без пустых мест (.g3 в 03-sections.css). Слайдера нет (убран 2026-12-04).
    tease=True — подборка со ссылкой на весь список («Все новости»): на широком экране видно до 8 карточек, на ноутбуке 6, уже — 4.
    demo=True — пометка «демо» в подписи, пока материал вымышленный. pages=(текущая, всего) — пагинация под карточками.
    filter=True — чипы-фильтры по темам карточек (поле topic) над карточками: «Все» и темы в порядке появления (компонент «Вкладки», Д21);
    пагинация — только у «Все». reveal — карточки раскрываются по порядку при первом показе (REVEAL), только без filter."""
    hl = 3 if h else 2
    n = '<p class="note-foot">%s</p>' % note if note else ''
    pg = pager(*pages) if pages else ''
    if not filter:
        cards = ''.join(img_card(c, demo, hl) for c in items)
        return sec('<div class="grid g3%s"%s>%s</div>%s%s' % (' tease' if tease else '', REVEAL if reveal else '', cards, pg, n), id=id, alt=alt, h=h)
    topics = []
    for c in items:
        if c.get('topic') and c['topic'] not in topics:
            topics.append(c['topic'])
    groups = [('Все', items, pg)] + [(t, [c for c in items if c.get('topic') == t], '') for t in topics]
    chips = ''.join('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d">%s</button>'
                    % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, t) for i, (t, _, _) in enumerate(groups))
    panels = ''.join('<div role="tabpanel" data-panel="%d"%s><div class="grid g3">%s</div>%s</div>'
                     % (i, '' if i == 0 else ' hidden', ''.join(img_card(c, demo, hl) for c in cs), p) for i, (_, cs, p) in enumerate(groups))
    return sec('<div data-tabs><div class="tab-chips cards-filter" role="tablist" aria-label="Темы">%s</div>%s</div>%s' % (chips, panels, n),
               id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Пагинация (по гайду Контура: guides.kontur.ru/components/navigation/paging)
# Вариант на страницах «Новости» и «Акции»; в библиотеку — после утверждения.
# Расчёт номеров — только здесь: pager() кладёт в data-items раскладку для каждой страницы, app.js её лишь перерисовывает.
def pager_items(cur, total):
    """Номера страниц и многоточия (None). До 7 страниц — все. На первых трёх — 1–5, …, последняя (ссылка «Дальше» не сдвигается).
    Дальше — выбранная и по две соседние, первая и последняя; многоточие может скрыть одну страницу только у 5-й с начала и с конца,
    при 8 страницах вместо этого показываются все."""
    if total <= 7 or (total == 8 and cur in (4, 5)):
        return list(range(1, total + 1))
    lo, hi = max(1, cur - 2), min(total, cur + 2)
    if cur <= 3:
        lo, hi = 1, 5
    elif cur >= total - 2:
        lo, hi = total - 4, total
    out = ([1, None] if lo >= 3 else [1] if lo == 2 else []) + list(range(lo, hi + 1))
    return out + ([None, total] if hi <= total - 2 else [total] if hi == total - 1 else [])


def pager(cur, total):
    """Пагинация: номера страниц, выбранная выделена, справа «Дальше» (на последней — серая). Под выбранной — подсказка о клавишах Ctrl + ← / →.
    На одну страницу не показывается."""
    if total < 2:
        return ''
    k = ('<span class="pg-keys" aria-hidden="true">%sCtrl%s</span>'
         % (I('arrow_back') if cur > 1 else '', I('arrow_forward') if cur < total else ''))
    li = ''.join('<li class="pg-gap" aria-hidden="true">…</li>' if p is None else
                 '<li><span class="pg-cur" aria-current="page">%d</span>%s</li>' % (p, k) if p == cur else
                 '<li><a class="pg-num" href="#" data-page="%d">%d</a></li>' % (p, p) for p in pager_items(cur, total))
    nx = ('<a class="pg-next" href="#" data-page="%d">Дальше%s</a>' % (cur + 1, I('chevron_right')) if cur < total
          else '<span class="pg-next is-off">Дальше%s</span>' % I('chevron_right'))
    # раскладки номеров для всех страниц (для перелистывания в дизайне): «|» между страницами, «-» — многоточие
    lay = '|'.join(' '.join('-' if p is None else str(p) for p in pager_items(c, total)) for c in range(1, total + 1))
    return ('<nav class="pager" aria-label="Страницы" data-cur="%d" data-total="%d" data-items="%s"><ul>%s</ul>%s</nav>'
            % (cur, total, lay, li, nx))


def title_link(title, href):
    """Заголовок секции — ссылка со стрелкой (группы сервисов в каталоге)."""
    return '<a href="%s">%s<span class="arrow"> <i class="ms" data-i="chevron_right" aria-hidden="true"></i></span></a>' % (href, title)


# ------------------------------------------------------------------ Изображение + текст
def img_text(title, paras, img, bullets=None, kicker=None, button=None, id=None, alt=False, side='left', sub=None, video=False):
    """Изображение или видео 4:3 и текст, медиа — 6 колонок сетки, текст — 4 колонки по центру другой половины. side — где медиа: 'left' или 'right'.
    Текст выше медиа — медиа выровнено по началу текста; медиа выше — текст по его центру.
    Порядок: надзаголовок, заголовок, абзацы, подзаголовок 3-го уровня (sub), список, кнопка. Обязательны заголовок, абзацы и медиа.
    Пункт списка с заголовком: '<h3>…</h3><p>…</p>', галочки у такого нет.
    Соседние секции ставить с картинкой на разных сторонах. video=True — img описывает ролик."""
    k = '<p class="kicker">%s</p>' % kicker if kicker else ''
    p = ''.join('<p>%s</p>' % x for x in paras)
    h3 = '<h3>%s</h3>' % sub if sub else ''
    bl = check_list(bullets) if bullets else ''
    pic = ('<div class="video"><div class="ph r-4x3" role="group" aria-label="Видео: %s">%s</div></div>' % (img.replace('"', '&quot;'), play_btn())
           if video else ph(img, '4x3'))
    media = '<div class="it-media">%s</div>' % pic
    body = '<div class="it-body">%s<h2>%s</h2>%s%s%s%s</div>' % (k, title, p, h3, bl, button or '')
    return sec('<div class="it">%s</div>' % (media + body if side == 'left' else body + media), id=id, alt=alt)


# ------------------------------------------------------------------ Карточки со значком
def icon_card(it, k=1, frame=True, id=None, go=False):
    """Карточка со значком (состав — в icon_cards). go — шеврон в правом верхнем углу у карточки-ссылки."""
    if not isinstance(it, dict):
        d = it[2] if len(it) > 2 else None
        it = dict(ico=it[0], title=it[1], **({'list': d} if isinstance(d, (list, tuple)) else {'text': d}))
    body = '<div class="contact-v">%s</div>' % it['value'] if it.get('value') else ''
    body += '<p>%s</p>' % it['text'] if it.get('text') else ''
    body += '<div class="ct-links">%s</div>' % ''.join('<a href="%s">%s</a>' % (u, t) for t, u in it['links']) if it.get('links') else ''
    body += '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in it['list']) if it.get('list') else ''
    body += '<div class="inc-foot">%s</div>' % it['button'] if it.get('button') else ''
    tag, attr = ('a', ' href="%s"' % it['href']) if it.get('href') else ('div', '')
    attr += ' data-theme="%s"' % it['theme'] if it.get('theme') else ''
    arrow = '<span class="ic-go">%s</span>' % I('chevron_right') if go and it.get('href') else ''
    pr = '<div class="inc-3d">%s</div>' % prompt_box(it['prompt'], '1:1') if it.get('prompt') else ''
    if it.get('src'):
        pr = '<img class="inc-pic" src="%s" alt="" loading="lazy" decoding="async" width="800" height="800">' % it['src']
    ico = '' if it.get('src') else '<span class="ico">%s</span>' % it['ico']
    return '<%s class="%s"%s>%s%s%s<h3 class="h4">%s</h3>%s</%s>' % (tag, 'card inc' if frame else 'adv', attr, ico, pr, arrow, it['title'], body, tag)


def icon_cards(items, h=None, note=None, id=None, alt=False, img=None, reveal=False):
    """Состав, ситуации, преимущества, входы для партнёров, способы связи. Карточки на подложке (на белом фоне серая, на сером белая), без рамки;
    значок сверху, под ним заголовок и содержимое. Шапка (h) всегда над карточками, кнопки и ссылки — справа от заголовка (head(..., right=...)).
    Сколько в ряду (до четырёх), решает ширина секции, ряды без пустых мест (.g3 в 03-sections.css).
    items = [(значок, заголовок[, описание или [пункты]]) или dict(ico, title, value, text, links, list, button, href), ...]:
    value — крупное значение под заголовком (телефон, почта), text — описание, links = [(текст, ссылка), ...] — ссылки столбиком,
    theme — цвет карточки (blue, night…): значок и заголовок крупнее; src — 3D-картинка 1:1 без фона вместо значка (декоративная); prompt — промпт такой картинки (служебное, когда промпты скрыты, виден значок);
    list — пункты, button — кнопка внизу карточки, href — карточка целиком ссылка (в правом верхнем углу шеврон),
    img — широкая картинка 21:9 над сеткой; reveal — карточки раскрываются по порядку при первом показе (REVEAL)."""
    n = '<p class="note-foot">%s</p>' % note if note else ''
    g = '<div class="grid g3 ic-grid"%s>%s</div>' % (REVEAL if reveal else '', ''.join(icon_card(it, k, True, id, go=True) for k, it in enumerate(items, 1)))
    if img:
        g = '<div class="inc-wide">%s%s</div>' % (ph(img, '21x9'), g)
    return sec('%s%s' % (g, n), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Сноска о ценах (обязательна везде, где показана цена)
PRICE_NOTE = ('* Цены указаны ориентировочно. Стоимость может отличаться в зависимости от региона и канала продажи, '
              'уточняйте у менеджера.')
PRICE_NOTE_SHORT = '* Ориентировочно, точную цену назовёт менеджер'  # под ценой в «Hero Banner с ценой» (Д18, решение пользователя 2026-12-06)


# ------------------------------------------------------------------ Таблицы
def _cell(c):
    if c is True:
        return '<span class="t-y" role="img" aria-label="Входит">%s</span>' % I('check', 'b')  # check-lg — толще, под жирное «входит»
    if c is False:
        return '<span class="t-n" role="img" aria-label="Не входит">%s</span>' % I('remove', 'b')
    return c


def grid_cols(n):
    """Ширины столбцов таблицы в колонках сетки: --lc — подписи строк, --tc — каждый из n столбцов значений."""
    tc = {1: 8, 2: 4, 3: 3, 4: 2}[n]
    return '--n:%d;--lc:%d;--tc:%d' % (n, 12 - n * tc, tc)


def tariff_table(title, cols, groups, lead=None, note=None, id=None, alt=False, service=None):
    """Таблица тарифов: значения слева, справа 2–4 тарифа на серых подложках во всю высоту.
    Шапка колонок — название, «кому подходит», цена (период справа от неё) и кнопка; шапка закреплена сверху, пока видна таблица
    (под шапкой сайта и подменю), Д9, решение пользователя 2026-12-06. Заголовок секции — над таблицей.
    В каждой группе сначала строки, где тарифы различаются, потом одинаковые (Д10).
    На телефоне вместо таблицы вкладки тарифов: подписи строк слева на месте, справа значения выбранного тарифа.
    cols = [dict(name, price, per, for_=None, extra=[...], href=None)]: с href кнопка «Подробнее» ведёт на страницу сервиса,
    без него «Оформить» открывает заявку на тариф (service — название сервиса для заявки).
    groups = [(название группы, [(строка, [значение по каждому тарифу])])]; значение True — ✓, False — «—»."""
    n = len(cols)
    # различающиеся строки — первыми, порядок внутри «различаются» и «одинаковые» прежний
    groups = [(g, sorted(rows, key=lambda r: len(set(repr(v) for v in r[1])) == 1)) for g, rows in groups]
    btns = [c.get('button') or (btn('Подробнее', c['href'], 'secondary') if c.get('href')
            else btn('Оформить', '#', 'primary', M('buy', service, re.sub('<[^>]+>', '', c['name'])))) for c in cols]
    price = ['<div class="tf-price"><p><b>%s</b> <span class="tf-per">%s</span></p>%s</div>'
             % (c['price'], c['per'], ''.join('<span>%s</span>' % x for x in c.get('extra', []))) for c in cols]
    fr = ['<p class="tf-for">%s</p>' % c['for_'] if c.get('for_') else '' for c in cols]
    hcells = ['<div class="tf-h" style="grid-column:%d"><h3 class="h4">%s</h3>%s<div class="tf-f">%s%s</div></div>' % (i + 2, c['name'], fr[i], price[i], btns[i])
            for i, c in enumerate(cols)]
    items, r = [], 0
    last = sum(1 + len(rows) for _, rows in groups)  # у последней строки таблицы линии нет
    for g, rows in groups:
        r += 1
        items.append('<h3 class="h4 tf-g" style="grid-row:%d;grid-column:1">%s</h3>' % (r, g))
        for label, vals in rows:
            r += 1
            if r < last:
                items.append('<div class="tf-line" style="grid-row:%d"></div>' % r)
            items.append('<div class="c0 tf-c" style="grid-row:%d;grid-column:1">%s</div>' % (r, label))
            items += ['<div class="tf-c" style="grid-row:%d;grid-column:%d">%s</div>' % (r, i + 2, _cell(v)) for i, v in enumerate(vals)]
    r += 1
    items.append('<div class="tf-end" style="grid-row:%d;grid-column:1"></div>' % r)  # отступ под последней строкой внутри подложек
    panels = ''.join('<div class="tf-panel" style="grid-row:1 / span %d;grid-column:%d"></div>' % (r, i + 2) for i in range(n))
    v = grid_cols(n)  # сноска получает те же переменные: её ширина = ширина колонок тарифов
    nt = '<p class="note-foot tf-note" style="%s">%s</p>' % (v, note) if note else ''

    # телефон, как таблица с одной колонкой значений: подписи строк слева на месте, справа значения выбранного тарифа;
    # вкладка меняет только значения (и цену с кнопкой над строками). Значения всех тарифов лежат рядом с [data-panel], лишние скрыты
    def vals(get):
        return ''.join('<div class="tf-mv" data-panel="%d"%s>%s</div>' % (i, '' if i == 0 else ' hidden', get(i)) for i in range(n))
    tabs = ''.join('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d">%s</button>'
                   % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, re.sub('<[^>]+>', '', c['name'])) for i, c in enumerate(cols))
    top = '<div class="tf-mtop">%s</div>' % vals(lambda i: fr[i] + price[i] + btns[i])
    body = ''.join('<h3 class="tf-mg">%s</h3>' % g + ''.join('<div class="tf-mrow"><div class="tf-ml">%s</div>%s</div>' % (l, vals(lambda i: _cell(vs[i])))
                                                            for l, vs in rows) for g, rows in groups)
    n4 = ' tf-n4' if len(cols) >= 4 else ''  # 4 тарифа и больше: вкладки уже до 1000px
    mob = '<div class="tf-mob%s" data-tabs><div class="tab-chips tf-tabs" role="tablist">%s</div>%s%s</div>' % (n4, tabs, top, body)
    inner = ('<div class="tf-scroll%s"><div class="tariffs tf-top" style="%s">%s</div>'
             '<div class="tariffs tf-body" style="%s">%s%s</div></div>%s%s'
             % (n4, v, ''.join(hcells), v, panels, ''.join(items), mob, nt))
    return sec(inner, id=id, alt=alt, h=head(title, lead))


def data_table(cols, rows, first='Услуга', h=None, note=None, id=None, alt=False, copy=None):
    """Таблица условий без тарифов: строки-полосы без линий, фон чередуется, группы — заголовками над полосами.
    cols — подписи столбцов значений (None — без строки подписей, например реквизиты), first — подпись первого столбца;
    rows = [[название, значение, ...] или 'Группа']. copy — текст кнопки под таблицей, она копирует все строки («Название: значение»)."""
    n = len(cols) if cols else max(len(r) for r in rows if not isinstance(r, str)) - 1
    hd = '<div class="dt-row dt-head"><div>%s</div>%s</div>' % (first, ''.join('<div>%s</div>' % c for c in cols)) if cols else ''
    # data-l — подпись столбца у каждого значения: на телефоне строка складывается в столбик и подписи видны над значениями
    lab = [''] + [' data-l="%s"' % re.sub('<[^>]+>', '', c).replace('"', '&quot;') for c in cols] if cols else []
    body = ''.join('<h3 class="h4 dt-grp">%s</h3>' % r if isinstance(r, str) else
                   '<div class="dt-row dt-line">%s</div>' % ''.join('<div%s>%s</div>' % (lab[i] if i < len(lab) else '', _cell(c)) for i, c in enumerate(r)) for r in rows)
    nt = '<p class="note-foot">%s</p>' % note if note else ''
    cp = '<button type="button" class="btn btn-secondary dt-copy" data-copy>%s</button>' % copy if copy else ''
    t = '<div class="dtable" style="%s">%s%s</div>%s%s' % (grid_cols(n), hd, body, cp, nt)
    return t if id == 'bare' else sec(t, id=id, alt=alt, h=h)  # id='bare' — без секции, для вставки в текст статьи


def vs_table(cols, pairs, h=None, id=None, alt=False, reveal=False):
    """Сравнение двух вариантов: две равные карточки по центру, по 4 колонки сетки: первая тихая с прочерками, вторая синяя с галочками.
    В шапке карточки — название варианта. Пункты одной темы стоят друг напротив друга: строки карточек — subgrid общей сетки.
    cols = [первый, второй]; pairs = [((заголовок, пояснение), (заголовок, пояснение)), ...] — пункт первого и второго варианта.
    reveal — карточки раскрываются по порядку при первом показе (REVEAL)."""
    def card(k, cls, ico, attr='', deco=''):
        items = ''.join('<li>%s<div><p class="vs-t">%s</p><p>%s</p></div></li>' % (ico, p[k][0], p[k][1]) for p in pairs)
        return '<div class="vs-card %s"%s>%s<div class="vs-top"><h3 class="h4">%s</h3></div><ul class="vs-list">%s</ul></div>' % (cls, attr, deco, cols[k], items)
    return sec('<div class="vs"%s style="--n:%d">%s%s</div>' % (REVEAL if reveal else '', len(pairs), card(0, 'vs-a', I('remove', 'b')),
                                                               card(1, 'vs-m', I('check', 'b'), ' data-theme="accent"')), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Аккордеон
def _acc_text(b):
    """Текст пункта без тегов оборачивается в абзац."""
    return b if re.match(r'\s*<(p|ul|ol|h\d|div|table)\b', b) else '<p>%s</p>' % b


PARTNER_ASK = 'Не нашли ответ? Напишите в сервисный отдел на <a href="mailto:%s">%s</a> или оставьте заявку' % (PARTNER_MAIL, PARTNER_MAIL)


ACC_ALL = ('<div class="acc-all"><button type="button" data-acc-all="open">Раскрыть все<i class="ms" data-i="expand_more" aria-hidden="true"></i></button>'
           '<button type="button" data-acc-all="close">Закрыть все<i class="ms" data-i="expand_less" aria-hidden="true"></i></button></div>')


# Уникальная секция страницы «Вопросы и ответы»: в библиотеку секций не входит (Д13, решение пользователя 2026-12-06).
def faq_tools(alt=False):
    """Над всеми группами вопросов: поле «Найти вопрос» (фильтрует вопросы по словам, группы без совпадений скрываются)
    и одна пара «Раскрыть все / Закрыть все» на всю страницу; если ничего не нашлось — сообщение и кнопка «Задать вопрос».
    Стоит в правой колонке, над списками вопросов; поле — то же, что «Найти город» в «Списке городов».
    В левой колонке, вровень с полем поиска и над заголовками групп, — кнопка «Задать свой вопрос» (решение пользователя 2026-12-06)."""
    find = ('<div class="field geo-find faq-find"><input type="search" autocomplete="off" aria-label="Найти вопрос" placeholder="Найти вопрос" '
            'aria-controls="faq-empty" data-faq-find>%s<button type="button" class="find-x" aria-label="Очистить поиск" data-find-x hidden>%s</button></div>'
            % (I('search'), I('close', 'b')))
    empty = ('<div class="faq-empty" id="faq-empty" aria-live="polite" hidden><p class="lead">По вашему запросу ничего не нашлось</p>%s</div>'
             % btn('Задать вопрос', '#', 'primary', M('ask')))
    ask = '<div class="faq-ask">%s</div>' % btn('Задать свой вопрос', '#', 'primary', M('ask'))
    return sec('<div class="acc-side">%s<div class="acc-box">%s%s%s</div></div>' % (ask, find, ACC_ALL, empty), alt=alt, cls='faq-tools')


def accordion(items, title, lead=None, link=None, ask=None, service=None, note=None, id=None, alt=False, all_btns=True):
    """Аккордеон: вопросы и ответы, состав и условия сервиса.
    Слева, вровень с первой карточкой и закреплены при прокрутке: заголовок (title), ссылка на раздел (link — HTML ссылки),
    подзаголовок (lead), кнопка. Справа над списком кнопки «Раскрыть все» и «Закрыть все» с шевронами.
    Каждый пункт — карточка на своей подложке (на белом фоне серая, на сером белая), между группами промежуток и подпись группы.
    При загрузке открыт первый пункт, открыть можно сколько угодно.
    items = [(название, html) или (значок, название, резюме, html), ...]; значок не выводится, резюме (может быть None) —
    второй строкой под названием; строка вместо кортежа — подпись группы.
    ask: True — кнопка «Задать свой вопрос», открывает форму вопроса (service — сервис для формы);
    'partner' — кнопка «Оставить заявку» к форме внизу страницы, в подзаголовке почта сервисного отдела; строка — своя кнопка (HTML).
    all_btns=False — без «Раскрыть все / Закрыть все» (страница «Вопросы и ответы»: одна пара на всю страницу в faq_tools)."""
    groups, cur = [], None
    for it in items:
        if isinstance(it, str):
            cur = [it, []]
            groups.append(cur)
            continue
        if cur is None:
            cur = [None, []]
            groups.append(cur)
        cur[1].append((it[0], None, it[1]) if len(it) == 2 else (it[1], it[2], it[3]))
    pm = '<span class="acc-pm" aria-hidden="true"></span>'  # плюс рисует CSS из двух черт: при открытии вертикальная ложится в минус
    out, first = '', True
    for g, rows in groups:
        cards = ''
        for name, summ, body in rows:
            s = '<span class="acc-sum">%s</span>' % summ if summ else ''
            cards += ('<details class="acc-card"%s><summary><span class="acc-t"><span>%s</span>%s</span>%s</summary>'
                      '<div class="acc-body">%s</div></details>' % (' open' if first else '', name, s, pm, _acc_text(body)))
            first = False
        out += '<div class="acc-grp">%s<div class="acc-list">%s</div></div>' % ('<p class="acc-grp-h">%s</p>' % g if g else '', cards)
    if id == 'bare':  # без секции и левой колонки, для вставки в текст статьи
        return '<div class="acc acc-cards">%s</div>' % out
    ctl = ACC_ALL if all_btns else ''
    b = ''
    if ask is True:
        b = btn('Задать свой вопрос', '#', 'primary', M('ask', service))
    elif ask == 'partner':
        b, lead = btn('Оставить заявку', '#form', 'primary'), lead or PARTNER_ASK
    elif ask:
        b = ask
    left = '<div class="acc-side-h"><h2>%s</h2>%s%s%s</div>' % (
        title, '<p class="acc-link">%s</p>' % link if link else '', '<p class="lead">%s</p>' % lead if lead else '',
        '<div class="acc-cta">%s</div>' % b if b else '')
    foot = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="acc-side">%s<div><div class="acc-box">%s<div class="acc acc-cards">%s</div></div>%s</div></div>'
               % (left, ctl, out, foot), id=id, alt=alt)


# ------------------------------------------------------------------ Шаги
def steps_v(items):
    """Шаги столбиком в колонках «Как подключить и как пользоваться»: номер слева, справа название и описание."""
    return '<div class="cert-steps">%s</div>' % ''.join(
        '<div><span class="step-n">%d</span><div><h4>%s</h4>%s</div></div>' % (i, t, '<p class="muted small">%s</p>' % d if d else '')
        for i, (t, d) in enumerate(((it, None) if isinstance(it, str) else it for it in items), 1))


def steps(items, h=None, id=None, alt=False, reveal=True):
    """Шаги: крупный бирюзовый номер «01» на синей плашке со скосом, под ним название и описание; без линий (вариант S3, утверждён 2026-12-04).
    Шагов 2, 3, 4 или 6, другое число сборка не пропустит: ряд должен делиться на 12 колонок сетки без пустых мест.
    На широком экране все в один ряд, уже — 6 по три, 4 по два (03-sections.css, 06-responsive.css).
    items = [(название, описание), ...]; строка вместо пары — шаг без описания.
    reveal — при первом показе шаги раскрываются по порядку: номер от скоса к скосу, за ним текст (app.js), на всех страницах."""
    out = ''
    for i, it in enumerate(items, 1):
        t, d = (it, None) if isinstance(it, str) else it
        out += '<div class="step"><span class="step-num" data-theme="accent">%02d</span><div class="step-t"><h3 class="h4">%s</h3>%s</div></div>' % (i, t, '<p>%s</p>' % d if d else '')
    n = len(items)
    if n not in (2, 3, 4, 6):
        raise ValueError('«Шаги»: %d — не по сетке, нужно 2, 3, 4 или 6' % n)
    return sec('<div class="steps steps-%d"%s style="--n:%d">%s</div>' % (n, REVEAL if reveal else '', n, out), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Цифры
def stats(figures, id=None, alt=False, h=None, note=None):
    """Цифры компании: значения с подписями, четыре — по 3 колонки сетки. figures = [(значение, подпись)];
    знак примерного количества — часть значения («500 000+»). h — шапка по желанию (по центру), note — сноска-источник."""
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="stats" style="--n:%d">%s</div>%s' % (len(figures), ''.join('<div class="stat"><b>%s</b><span>%s</span></div>' % i for i in figures), n),
               id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Расчёт
# Уникальная секция страницы «Рули с выгодой»: в библиотеку секций не входит.
def savings(title, paras, rows, compare, gain, note=None, id=None, alt=False):
    """Расчёт выгоды: цена до и после скидки. rows = [(услуга, скидка, обычная цена, цена со скидкой)],
    compare = [(название, [(слагаемое, сумма), ...], сумма)] — два блока рядом, второй (выгодный) выделен тёмным; gain = (название, сумма)."""
    r = ''.join('<li><span>%s<small>%s</small></span><span class="sv-price"><s>%s</s><b>%s</b></span></li>' % x for x in rows)
    c = ''.join('<div><h3 class="h4">%s</h3>%s<b>%s</b></div>' % (t, ''.join('<p><span>%s</span><span>%s</span></p>' % p for p in parts), v) for t, parts, v in compare)
    nt = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="calc"><div class="it-body"><h2>%s</h2>%s</div><div><div class="card sv-card"><ul class="sv-rows">%s</ul>'
               '<div class="sv-sum">%s</div><p class="sv-gain"><span>%s</span><b>%s</b></p></div>%s</div></div>'
               % (title, ''.join('<p>%s</p>' % p for p in paras), r, c, gain[0], gain[1], nt), id=id, alt=alt)


# ------------------------------------------------------------------ Условия и калькулятор выплаты
# Уникальная секция страницы «Финансовый защитник»: в библиотеку секций не входит.
def payout(title, lead, when, steps_, then, how, tariffs, debt, rng, pct=10, what=('Сумма долга', 'от долга'), note=None, id=None, alt=False):
    """Условия выплаты и калькулятор: слева шаги «когда», справа ползунок с суммой долга и выплата по каждому тарифу.
    steps_ = [(условие, пояснение), ...], tariffs = [(название, лимит), ...], debt — сумма при загрузке, rng = (от, до, шаг); «до» — долг, при котором достигнут самый высокий лимит, дальше выплата не растёт. what — подпись суммы и «от чего» процент. Счёт — в app.js, [data-payout]."""
    rub = lambda n: format(n, ',').replace(',', '\u00a0') + '\u00a0₽'
    st = ''.join('<div><span class="step-n">%d</span><div><h4>%s</h4><p class="muted">%s</p></div></div>' % (i, a, b) for i, (a, b) in enumerate(steps_, 1))
    base = debt * pct // 100
    tr = ''.join('<div data-limit="%d"><h4>%s</h4><b>%s</b><small>%s</small></div>'
                 % (lim, t, rub(min(base, lim)), 'Максимум тарифа' if base >= lim else '%d%% %s' % (pct, what[1])) for t, lim in tariffs)
    card = ('<div class="card po-card" data-payout="%d" data-of="%s"><h3>%s</h3>'
            '<label class="po-debt"><span>%s</span><output>%s</output><input type="range" min="%d" max="%d" step="%d" value="%d"></label>'
            '<div class="po-ends"><span>%s</span><span>%s</span></div>'
            '<div class="po-res" aria-live="polite">%s</div></div>'
            % (pct, what[1], how, what[0], rub(debt), rng[0], rng[1], rng[2], debt, rub(rng[0]), rub(rng[1]) + ' и больше', tr))
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="calc"><div class="po-when"><h3>%s</h3><div class="cert-steps">%s</div><p class="po-then">%s</p></div><div>%s%s</div></div>'
               % (when, st, then, card, n), id=id, alt=alt, h=head(title, lead))


# ------------------------------------------------------------------ Входит и не входит
def two_cards(cards, h=None, note=None, id=None, alt=False):
    """Две карточки рядом. Поля карточки — dict: title (h3), sub (подзаголовок), body (произвольный html: абзацы, h4, кнопки),
    list (пункты с галочкой), dash (пункты с прочерком), steps (нумерованные шаги столбиком: [(название, описание)]),
    foot (низ карточки, прижат книзу: кнопки; отдельного телефона с подписью нет — номер пишется в тексте, решение пользователя 2026-12-06). Незаполненные поля не выводятся, порядок полей постоянный."""
    def card(c):
        top = ('<div><h3>%s</h3>%s</div>' % (c['title'], '<p class="muted">%s</p>' % c['sub'] if c.get('sub') else '')) if c.get('title') else ''
        return '<div class="card cn">%s%s%s%s%s%s</div>' % (
            top, c.get('body') or '', check_list(c['list']) if c.get('list') else '', check_list(c['dash'], 'check dash') if c.get('dash') else '',
            steps_v(c['steps']) if c.get('steps') else '', '<div class="cn-foot">%s</div>' % c['foot'] if c.get('foot') else '')
    n = '<p class="note-foot">%s</p>' % note if note else ''
    return sec('<div class="grid g2">%s</div>%s' % (''.join(card(c) for c in cards), n), id=id, alt=alt, h=h)


def yes_no(yes, no, titles=('Входит', 'Не входит'), h=None, note=None, id=None, alt=False):
    """«Две карточки» со списками: галочки и прочерки (входит и не входит, подходит и не подходит)."""
    return two_cards([dict(title=titles[0], list=yes), dict(title=titles[1], dash=no)], h=h, note=note, id=id, alt=alt)


# ------------------------------------------------------------------ География
# Списки городов, вынесенные из страниц (geography(..., data=...)): ключ → список. Сборка пишет их в shared/assets/cities.js.
CITY_DATA = {}


def geography(groups, title, lead=None, note=None, id=None, alt=False, button=None, search=False, pick=None, data=None, none=None):
    """Где доступна услуга. Сверху заголовок, подзаголовок, сноска и кнопка, под ними строка с полем поиска и вкладками услуг
    (если групп несколько), ниже города на всю ширину: 3, 4 или 6 колонок по сетке, на телефоне 2. Карточка выбранного города — над списком, под строкой поиска.
    groups — список городов или [(название, [города]), ...]: тогда вкладки-чипы с числом городов.
    Больше 24 городов — видно 24 и ссылка «Показать все города»; весь список открывается в области высотой до половины экрана с прокруткой.
    search=True (для длинных списков) — поле «Найти город» без подписи над списком; ответ — карточка города над списком.
    button — кнопка справа от заголовка; если города нет, поиск показывает её и в ответе.
    pick (нужен search=True) — кнопка заявки для карточки города: города в списке кликабельные, клик открывает ту же карточку, что и поиск;
    выбранный город синий с крестиком, второй клик снимает выбор и закрывает карточку.
    data — ключ для длинных списков (сотни городов): города не пишутся в страницу, а лежат в shared/assets/cities.js
    (window.MSG_CITIES['<ключ>-<номер вкладки>']), список заполняет app.js. Файл подключается обычным <script>, поэтому работает и без сервера.
    none — ответ поиска, если города нет в списке (по умолчанию «В этом городе услуги нет»): для сервисов, которые работают по всей России."""
    li = '<li><button type="button" data-city aria-pressed="false">%s</button></li>' if pick else '<li>%s</li>'

    def cities(items, k=0):
        many = len(items) > 24
        more = ('<button type="button" class="link-more geo-more" data-more>Показать все города (%d)</button>' % len(items) if many else '')
        if data:
            CITY_DATA['%s-%d' % (data, k)] = list(items)
            ul = '<ul class="plain cities geo-cities%s" data-cities="%s-%d"%s></ul>' % (' more' if many else '', data, k, ' data-pick' if pick else '')
        else:
            ul = '<ul class="plain cities geo-cities%s">%s</ul>' % (' more' if many else '', ''.join(li % c for c in items))
        return '<div class="geo-scroll">%s</div>%s' % (ul, more)
    find = ('<div class="field geo-find"><input type="search" autocomplete="off" aria-label="Найти город" placeholder="Найти город" data-geo-find%s>'
            '%s</div>' % (' data-none="%s"' % none if none else '', I('search'))) if search else ''
    res = '<div class="geo-res" aria-live="polite"></div>' if search else ''
    res += '<template class="geo-pick">%s</template>' % pick if pick else ''
    n = '<p class="note-foot">%s</p>' % note if note else ''
    b = '<div class="btns">%s</div>' % button if button else ''
    side = '<div class="geo-side">%s%s%s%s</div>' % (head(title, lead), n, b, res)
    if isinstance(groups[0], str):
        lst = '<div class="geo-wrap">%s</div>' % cities(groups)
    else:
        tabs = ''.join('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d">%s <span class="count">%d</span></button>'
                       % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, nm, len(it)) for i, (nm, it) in enumerate(groups))
        panels = ''.join('<div class="geo-wrap" role="tabpanel" data-panel="%d"%s>%s</div>' % (i, '' if i == 0 else ' hidden', cities(it, i))
                         for i, (nm, it) in enumerate(groups))
        lst = '<div data-tabs><div class="tab-chips" role="tablist">%s</div>%s</div>' % (tabs, panels)
    return sec('<div class="geo">%s<div class="geo-list">%s%s</div></div>' % (side, find, lst), id=id, alt=alt)


# ------------------------------------------------------------------ Способы связи
# Уникальная секция страницы «Контакты»: в библиотеку секций не входит.
YMAPS = 'https://yandex.ru/maps/?text='
YMAPS_WIDGET = 'https://yandex.ru/map-widget/v1/?z=16&text='


def copy_btn(text, attr, short=False):
    """Квадратная кнопка копирования: иконка и подпись. short — на узких темах подпись прячется, остаётся иконка."""
    return ('<button type="button" class="ct-copy%s" %s>%s<span>%s</span></button>'
            % (' ct-copy-short' if short else '', attr, I('content_copy'), text))


def _ct_contact(it):
    """Контакт темы: почта с кнопкой «Скопировать» (mail) или ссылка-кнопка (link = (текст, адрес))."""
    if it.get('mail'):
        a = it['mail']
        return ('<div class="ct-mail"><a href="mailto:%s">%s</a>%s</div>'
                % (a, a.replace('@', '<wbr>@'), copy_btn('Скопировать', 'data-copy="%s" aria-label="Скопировать адрес"' % a, True)))
    t, u = it['link']
    return '<a class="ct-pill" href="%s">%s</a>' % (u, t)


def _ct_row(title, side, body, cls='', id=None):
    h = '<h2>%s</h2>' % title if title else ''
    i = ' id="%s"' % id if id else ''
    return '<div class="ct-row %s"%s><div class="ct-side">%s%s</div><div class="ct-body">%s</div></div>' % (cls, i, h, side, body)


def contact_rows(call, topics, messengers, offices, reqs, topics_title='Написать нам', copy='Скопировать реквизиты', id=None, alt=False):
    """Уникальная секция страницы «Контакты», в библиотеку не входит. Блоки строками без линий: слева название, справа содержимое;
    в контейнере до 1200px (экран 1280 и уже) название над содержимым.
    call = (заголовок, текст, телефон-ссылка, подсказка, кнопка) — колл-центр: справа крупный телефон, подсказка, кнопка.
    topics = [dict(title, text, mail=... или link=(текст, адрес))] — темы на подложке 2×2, контакт сразу под пояснением;
    messengers = [(название, адрес, значок)] — кнопки слева под названием блока тем.
    offices = [(город, адрес с индексом, [строки])] — каждый офис строкой: слева адрес-ссылка на Яндекс Карты (город после индекса),
    вид офиса и часы; справа Яндекс Карта 21:9 (на карту — адрес дома, без офиса: иначе Яндекс ищет организации). «Офисы» над первым адресом.
    reqs = [(подпись, значение)] — реквизиты парами в 2 колонки, слева кнопка копирования всех строк.
    Кнопки (мессенджеры, копирование, ссылки) квадратные: на белом фоне серые, на подложке темы белые."""
    title, text, tel, hint, button = call
    out = _ct_row(title, '<p>%s</p>' % text, '<div class="ct-call">%s<p class="muted">%s</p>%s</div>' % (tel, hint, button))
    side = '<div class="ct-acts">%s</div>' % ''.join('<a class="ct-pill" href="%s">%s%s</a>' % (u, ico, n) for n, u, ico in messengers)
    tiles = ''.join('<article class="ct-topic"><h3>%s</h3><p class="muted">%s</p><div class="ct-acts">%s</div></article>'
                    % (t['title'], t['text'], _ct_contact(t)) for t in topics)
    out += _ct_row(topics_title, side, '<div class="ct-topics">%s</div>' % tiles)
    for k, (city, addr, lines) in enumerate(offices):
        idx, rest = addr.split(', ', 1)
        full = '%s, %s, %s' % (idx, city, rest)
        q = quote(re.split(r', (?:БЦ|этаж|офис|кабинет)\b', full)[0])
        place = ('<div class="ct-place"><p><a class="ct-addr" href="%s%s" target="_blank" rel="noopener">%s</a></p>%s</div>'
                 % (YMAPS, q, full, ''.join('<p class="muted">%s</p>' % x for x in lines)))
        mp = ('<div class="ct-map"><iframe src="%s%s" title="Яндекс Карта: %s" loading="lazy" allowfullscreen></iframe></div>'
              % (YMAPS_WIDGET, q, full.replace('"', '&quot;')))
        out += _ct_row('Офисы' if k == 0 else '', place, mp, 'ct-office', 'offices' if k == 0 else None)
    req = ''.join('<div class="ct-req"><dt>%s</dt><dd>%s</dd></div>' % r for r in reqs)
    out += _ct_row('Реквизиты', copy_btn(copy, 'data-copy'), '<dl class="ct-reqs">%s</dl>' % req, id='requisites')
    return sec(out, id=id, alt=alt)


# ------------------------------------------------------------------ Вкладки на всю страницу
# Уникальная секция страницы «Акции»: в библиотеку секций не входит.
def page_tabs(items):
    """Вкладки на всю страницу: переключают все секции под ними. items = [(якорь, название, секции), ...]; ссылка с якорем открывает свою вкладку."""
    chips, panels = '', ''
    for i, (key, name, html) in enumerate(items):
        chips += ('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d" data-tab-id="%s">%s</button>'
                  % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, key, name))
        panels += '<div role="tabpanel" data-panel="%d"%s>%s</div>' % (i, '' if i == 0 else ' hidden', html)
    return '<div class="page-tabs" data-tabs><div class="wrap"><div class="tab-chips" role="tablist">%s</div></div>%s</div>' % (chips, panels)


# ------------------------------------------------------------------ Галерея
def gallery(items, h=None, id=None, alt=False):
    """Галерея, все изображения 3:2, подпись под изображением. items = [(что изображено, подпись), ...].
    4 и больше — слайдер на всю ширину экрана: изображение — 6 колонок сетки, видно два и край третьего;
    стрелки справа от заголовка, под слайдером по центру точки. 3 и меньше — сетка в ширину контента: три в ряд, два пополам, одно на половину ширины."""
    fig = lambda i, c: '<figure class="gal-item">%s<figcaption>%s</figcaption></figure>' % (ph(i, '3x2'), c)
    if len(items) <= 3:
        return sec('<div class="grid g3">%s</div>' % (''.join(fig(i, c) for i, c in items)), id=id, alt=alt, h=h)
    arrows = ('<div class="slider-arrows"><button class="slider-btn slider-prev" aria-label="Назад">%s</button>'
              '<button class="slider-btn slider-next" aria-label="Вперёд">%s</button></div>' % (I('chevron_left'), I('chevron_right')))
    hd = h.replace('</div></div>', '</div>%s</div>' % arrows, 1) if h else '<div class="sec-head"><div></div>%s</div>' % arrows
    return ('<section class="sec gal%s"%s><div class="slider gal-sl"><div class="wrap">%s</div><div class="slider-track">%s</div>'
            '<div class="slider-nav gal-nav"><div class="dots"></div></div></div></section>'
            % (' alt' if alt and alt != 'light' else '', ' id="%s"' % id if id else '', hd, ''.join(fig(i, c) for i, c in items)))


# ------------------------------------------------------------------ Отзывы
REVIEW_SOURCES = ['Яндекс Карты', '2ГИС']
# ссылки на страницы отзывов — заглушки, адресов клиента нет; названия площадок в секции синие, как ссылки (решение пользователя 2026-12-06)
REVIEW_LINKS = {'Яндекс Карты': '#', '2ГИС': '#'}
# логотипы площадок с белой надписью, для синих и тёмных карточек (файл, ширина и высота). Источники: словесный знак Яндекс Карт — yastatic.net/q/logoaas,
# метка — yandex.ru/maps/favicon.svg, логотип 2ГИС — info.2gis.ru (все через Wikimedia Commons)
# логотипы одноцветные, цветом текста карточки (решение пользователя 2026-12-25): файл — маска, класс и пропорции в 03-sections.css
REVIEW_LOGOS = {'Яндекс Карты': 'rv-yandex', '2ГИС': 'rv-2gis'}
REVIEWS_SCORE = ('4,9', '1 200')  # средняя оценка и число отзывов — заглушки, данных клиента нет


def reviews(items, title='Отзывы', lead=None, score=REVIEWS_SCORE[0], count=REVIEWS_SCORE[1], id=None, alt=False):
    """Отзывы: сверху заголовок в одну линию со стрелками слайдера (решение пользователя 2026-12-25), под ним слева средняя оценка (число, справа от него число отзывов в две строки; под ними пять звёзд
    в синих квадратах — последний закрашен на дробную часть оценки); справа слайдер по две карточки. В карточке звёзды, текст, внизу слева логотип площадки (REVIEW_LOGOS), в правом углу дата.
    Секция тёмно-синяя, карточки синие (решение 2026-12-22, раунд 3): alt True и False со страниц не действуют, другой фон — словом (alt='aqua'). Месяц в дате — с большой буквы.
    items = [(имя, город, услуга, текст, дата[, источник]), ...]: имя, город и услуга не выводятся; источник — «Яндекс Карты» или «2ГИС»
    (если не указан, в демо чередуются)."""
    val = float(score.replace(',', '.'))
    squares = ''.join('<span style="--fill:%d%%">%s</span>' % (round(max(0, min(1, val - i)) * 100), I('star', 'fill')) for i in range(5))
    cards = ''
    for k, r in enumerate(items):
        src = r[5] if len(r) > 5 else REVIEW_SOURCES[k % 2]
        logo = '<i class="rv-logo %s" role="img" aria-label="%s"></i>' % (REVIEW_LOGOS[src], src) if src in REVIEW_LOGOS else src
        cards += ('<article class="rv-card" data-theme="panel"><div class="rv-stars" role="img" aria-label="5 из 5">%s</div><p class="rv-text">%s</p>'
                  '<div class="rv-foot"><a class="rv-src" href="%s">%s</a><span>%s</span></div></article>' % (I('star', 'fill') * 5, r[3], REVIEW_LINKS.get(src, '#'), logo, r[4][:1].upper() + r[4][1:]))
    # число отзывов — в две строки справа от оценки, последняя строка по базовой линии цифры (Д12)
    top = '<div class="rv-head">%s%s</div>' % ('<h2>%s</h2>' % title if title else '', '<p class="lead">%s</p>' % lead if lead else '') if title or lead else ''
    side = ('<div class="rv-side"><div class="rv-score"><div class="rv-num"><b>%s</b><p class="caption">по %s отзывам<br>на <a href="%s">Яндекс Картах</a> и в <a href="%s">2ГИС</a></p></div>'
            '<div class="rv-big" role="img" aria-label="Средняя оценка %s из 5">%s</div></div></div>'
            % (score, count,
               REVIEW_LINKS['Яндекс Карты'], REVIEW_LINKS['2ГИС'], score, squares))
    return sec('<div class="rv">%s%s<div class="slider rv-slider"><div class="slider-track">%s</div>%s</div></div>' % (top, side, cards, slider_nav()), id=id, alt=alt if isinstance(alt, str) else 'night')


# ------------------------------------------------------------------ Документы
# тип файла → иконка Material Symbols вместо надписи
FILE_ICONS = {'PDF': 'picture_as_pdf', 'DOCX': 'description', 'DOC': 'description', 'XLSX': 'table', 'PPTX': 'slideshow', 'ZIP': 'folder_zip'}


def documents(items, h=None, id=None, alt=False):
    """Карточки документов без обводки на подложке, до четырёх в ряду (один-два — на всю ширину, два пополам): иконка типа файла, название, размер и дата, справа значок скачивания.
    Тип файла показывает только иконка (подпись для чтения с экрана). Карточка целиком — ссылка.
    items = [(название, 'PDF, 320 КБ, от 01.09.2026'[, ссылка]), ...] или [dict(title, type, size, date, href)]."""
    cards = ''
    for f in items:
        if isinstance(f, dict):
            kind, meta, title, href = f['type'], '%s, %s' % (f['size'], f['date']), f['title'], f.get('href')
        else:
            kind, meta = f[1].split(', ', 1)
            title, href = f[0], f[2] if len(f) > 2 else None
        cards += ('<a class="file" href="%s"%s><span class="file-type" role="img" aria-label="%s">%s</span>'
                  '<span class="file-body"><span class="file-title">%s</span><span class="file-meta">%s</span></span>'
                  '<span class="file-dl">%s</span></a>'
                  % (href or '#', ' target="_blank" rel="noopener"' if href else '', kind, I(FILE_ICONS.get(kind, 'draft')), title, meta, I('download')))
    if id == 'bare':  # без секции, для вставки в текст статьи: карточки столбиком
        return '<div class="files">%s</div>' % cards
    # до четырёх в ряду (.g3); один-два растягиваются на всю ширину: два пополам, один целиком (решение пользователя 2026-12-06)
    g = {1: '', 2: ' g2'}.get(len(items), ' g3')
    return sec('<div class="grid%s">%s</div>' % (g, cards), id=id, alt=alt, h=h)


# ------------------------------------------------------------------ Форма
SERVICE_NAMES = ['Домовой сервис', 'Чекап недвижимости', 'Приёмка от застройщика', 'Оценка недвижимости', 'Техпомощь на дороге', 'Рули с выгодой',
                 'Гарантия на шины и диски', 'Шиномонтаж', 'Финансовый защитник', 'МультиЗащита', 'Личный эксперт для самозанятых', 'Юридическая помощь']


def field(label, name, req=False, kind='text', hint='', cls='', tip=None, extra=''):
    """kind: тип поля ввода, 'area', 'service' (список сервисов) или список вариантов; hint — подсказка внутри поля, tip — строка под ним.
    Подпись связана с полем: <label for="f-имя"> и id="f-имя"; строка под полем — aria-describedby. Если на странице
    несколько полей с одним именем (окно заявки и форма в секции), сборка добавляет к id номер (unique_ids). extra — ещё атрибуты поля
    (autocomplete и т. п.)."""
    r = ' <i>*</i>' if req else ''
    fid = 'f-' + name
    bad = 'err' in cls.split()  # демо ошибки (библиотека компонентов): как после проверки формы в app.js
    desc = ' '.join(x for x in ('%s-err' % fid if bad else '', '%s-tip' % fid if tip else '') if x)
    q = ' id="%s"' % fid + (' required' if req else '') + (' aria-invalid="true"' if bad else '') + (' aria-describedby="%s"' % desc if desc else '') + extra
    ph_ = ' placeholder="%s"' % (hint or ' ')  # пробел — чтобы стили отличали пустое поле от заполненного (:placeholder-shown)
    if kind == 'service':
        kind, hint = SERVICE_NAMES, hint or 'Выберите сервис'
    if isinstance(kind, (list, tuple)):
        inp = '<select name="%s"%s><option value="">%s</option>%s</select>' % (name, q, hint or 'Выберите', ''.join('<option value="%s">%s</option>' % (x, x) for x in kind))
    elif kind == 'area':
        inp = '<textarea name="%s"%s%s></textarea>' % (name, ph_, q)
    else:
        inp = '<input name="%s" type="%s"%s%s>' % (name, kind, ph_, q)
    t = ('<p class="err-msg" id="%s-err">Заполните поле</p>' % fid if bad else '') + ('<p class="form-hint" id="%s-tip">%s</p>' % (fid, tip) if tip else '')
    return '<div class="field%s"><label for="%s">%s%s</label>%s%s</div>' % ((' ' + cls) if cls else '', fid, label, r, inp, t)


def seg(label, name, options, cls=''):
    """Переключатель: options = [(значение, подпись), ...], выбран первый. Название группы — подпись над ней (aria-labelledby)."""
    o = ''.join('<label><input type="radio" name="%s" value="%s"%s><span>%s</span></label>' % (name, v, ' checked' if i == 0 else '', t)
                for i, (v, t) in enumerate(options))
    return ('<div class="field"><span class="field-l" id="f-%s-l">%s</span><div class="seg%s" role="radiogroup" aria-labelledby="f-%s-l">%s</div></div>'
            % (name, label, (' ' + cls) if cls else '', name, o))


_UID_RE = re.compile(r'\b(for|id|aria-describedby|aria-labelledby)="f-([\w-]+?)(-tip|-err|-l)?"')


def unique_ids(html):
    """Поля с одинаковым именем на одной странице (окно заявки, форма в секции) получают разные id: f-name, f-name-2, …
    Поле открывает <label for="f-…"> или подпись переключателя id="f-…-l"; id поля, строка под ним и ссылки на них идут следом."""
    seen, cur = {}, {}

    def fix(m):
        attr, base, suf = m.group(1), m.group(2), m.group(3) or ''
        if (attr == 'for' and not suf) or (attr == 'id' and suf == '-l'):
            seen[base] = seen.get(base, 0) + 1
            cur[base] = base if seen[base] == 1 else '%s-%d' % (base, seen[base])
        return '%s="f-%s%s"' % (attr, cur.get(base, base), suf)
    return _UID_RE.sub(fix, html)


_PHONE_F = lambda: field('Телефон', 'phone', True, 'tel', '+7 ___ ___-__-__')
_MAIL_F = lambda req=False: field('E-mail', 'email', req, 'email')  # без подсказки в поле (решение пользователя 2026-12-05)
_ROW = lambda a, b: '<div class="row2">%s%s</div>' % (a, b)

# Дополнительные поля заявки: показываются у тех сервисов, где от них зависит ответ (SERVICE_FIELDS).
EXTRA_FIELDS = {'city': field('Город', 'city', True, hint='Например, Казань'), 'area': field('Площадь, м²', 'area', kind='number', hint='Например, 54'),
                'keys': field('Дата передачи ключей', 'keys', kind='date'), 'bank': field('Банк', 'bank', hint='Куда нужен отчёт')}


def extras(names=None):
    """names=None — все поля скрыты, нужные показывает окно заявки; иначе только перечисленные."""
    hide = ' hidden' if names is None else ''
    return '<div class="extras"%s>%s</div>' % (hide, ''.join(
        '<div data-extra="%s"%s>%s</div>' % (k, hide, EXTRA_FIELDS[k]) for k in (EXTRA_FIELDS if names is None else names)))


def svc_line(service=None):
    """Сервис (с тарифом) и акция заявки — скрытые поля формы, на экране их нет (плашка «Сервис: …» убрана, решение пользователя 2026-12-06).
    В окне заявки их заполняет app.js из кнопки, которая открыла окно."""
    return ('<input type="hidden" name="service" value="%s"><input type="hidden" name="promo" value="">' % (service or ''))


def ask_fields(extra=''):
    """Форма вопроса: имя, вопрос и способ ответа; контактное поле зависит от способа.
    Мессенджер один — MAX (ответ клиента от 16.12.2026)."""
    return (field('Имя', 'name', True) + field('Ваш вопрос', 'question', True, 'area', 'Опишите ситуацию или спросите об условиях') + extra
            + seg('Как ответить', 'reply', [('call', 'Звонок'), ('chat', 'MAX'), ('mail', 'E-mail')])
            + '<div data-reply="call">%s</div>' % _PHONE_F()
            + '<div data-reply="chat" hidden>%s</div>' % field('Телефон в MAX', 'chat', True, 'tel', '+7 ___ ___-__-__')
            + '<div data-reply="mail" hidden>%s</div>' % _MAIL_F(True))


# Виды форм: обычная заявка, партнёр по продажам, исполнитель услуг, вопрос. Заявления на возврат на сайте нет (ответ клиента от 16.12.2026).
# Поля партнёра и исполнителя — по ответам клиента от 02.12.2026; города у исполнителя добавлены по решению пользователя 2026-12-03 (аудит, часть 2).
# 2026-12-05 (решение пользователя): у партнёра и исполнителя убраны юридическое наименование и ИНН, вместо «Контактного лица» — «Имя»;
# у партнёра убран «Интересующий продукт», у исполнителя — «Кто вы», города необязательны.
# Функция полей получает extra — готовый HTML дополнительных полей (программа участия в заявке партнёра).
_PARTNER_OK = 'Сервисный отдел МСГ свяжется с вами в течение 1 рабочего дня и обсудит условия.'


def _contractor(extra=''):
    return (_ROW(field('Имя', 'name', True), _PHONE_F()) + _MAIL_F(True)
            + field('Города', 'cities', hint='Например, Казань и Набережные Челны')
            + field('Какие услуги выполняете', 'works', True, 'area', 'Перечислите услуги') + extra)


FORM_KINDS = {
    'sales': (lambda extra='': _ROW(field('Имя', 'name', True), _PHONE_F()) + _MAIL_F(True) + extra,
              'Отправить заявку', _PARTNER_OK),
    'contractor': (_contractor, 'Отправить заявку', _PARTNER_OK),
    'ask': (ask_fields, 'Отправить вопрос', 'Ответим выбранным способом в течение 30 минут в рабочее время: %s.' % WORK_HOURS),
}
OK_TITLES = {'ask': 'Вопрос отправлен'}


def agree():
    # согласие и политика — разные документы; открываются в новой вкладке, чтобы не терять заполненную форму
    doc = lambda text, page: '<a href="%s" target="_blank" rel="noopener">%s</a>' % (L(page), text)
    return ('<label class="agree"><input type="checkbox" required> <span>Даю %s в соответствии с %s</span></label>'
            % (doc('согласие на обработку персональных данных', 'consent'), doc('Политикой обработки персональных данных', 'privacy')))


def form_fields(service=None, modal=False, kind=None, fields=None, extra=''):
    """extra — готовый HTML дополнительных полей: список акций, сервис в вопросе, программа для партнёра."""
    need = SERVICE_FIELDS.get(service, []) if fields is None else fields
    ex = extras() if modal else extras(need) if need else ''
    if kind:
        fields, send, ok = FORM_KINDS[kind]
        body = svc_line(service) + ask_fields(ex + extra) if kind == 'ask' else fields(extra)
        return ('<form class="form" novalidate>%s%s<button class="btn btn-primary btn-block" type="submit">%s</button></form>'
                '<div class="success"><span class="ok"><i class="ms ms-b" data-i="check" aria-hidden="true"></i></span><h3>%s</h3><p class="muted">%s</p>'
                '<button class="btn btn-secondary" type="button" data-reset>Отправить ещё одну</button></div>'
                % (body, agree(), send, OK_TITLES.get(kind, 'Заявка принята'), ok))
    cert = field('Номер сертификата', 'cert', hint='Например, ДС-000123', cls='only-cert') if modal else ''
    hours = 'Свяжемся с вами в течение 30 минут в рабочее время: %s.' % WORK_HOURS
    # владельцу сертификата рабочие часы не показываем: колл-центр принимает обращения круглосуточно
    ok = ('<p class="muted not-cert">%s</p><p class="muted only-cert">Оператор свяжется с вами. Если помощь нужна срочно, позвоните: '
          '<a href="tel:%s">%s</a>, круглосуточно.</p>' % (hours, PHONE_TEL, PHONE) if modal else '<p class="muted">%s</p>' % hours)
    return ('<form class="form" novalidate>%s'
            '%s%s%s%s%s'
            '%s<button class="btn btn-primary btn-block" type="submit">Отправить заявку</button>%s</form>'
            '<div class="success"><span class="ok"><i class="ms ms-b" data-i="check" aria-hidden="true"></i></span><h3>Заявка принята</h3>%s'
            '<button class="btn btn-secondary" type="button" %s>%s</button></div>'
            % (svc_line(service), _ROW(field('Имя', 'name', True, extra=' autocomplete="name"'), _PHONE_F()), _MAIL_F(), ex + extra, cert,
               field('Комментарий', 'comment', kind='area', hint='Опишите ситуацию или вопрос'), agree(),
               ('<p class="form-hint"><span class="not-cert">Перезваниваем %s. </span>Срочная помощь по сертификату: <a href="tel:%s">%s</a>, круглосуточно</p>'
                % (WORK_HOURS, PHONE_TEL, PHONE)) if modal else '', ok,
               'data-close' if modal else 'data-reset', 'Закрыть' if modal else 'Отправить ещё одну'))


def modal_html():
    return ('<div class="modal" id="modal" role="dialog" aria-modal="true" aria-labelledby="modal-t"><div class="modal-box">'
            '<button class="modal-x" aria-label="Закрыть"><i class="ms ms-b" data-i="close" aria-hidden="true"></i></button><h3 id="modal-t">Оставить заявку</h3>'
            '<p class="muted modal-sub" id="modal-s">Перезвоним, ответим на вопросы и поможем подобрать сервис</p>'
            '<div class="mtabs" role="tablist" aria-label="Вид заявки">%s</div>'
            '<div class="form-wrap fw-main">%s</div><div class="form-wrap fw-ask">%s</div>'
            '<div class="fw-partner">%s<div class="form-wrap" data-who="sales">%s</div>'
            '<div class="form-wrap" data-who="contractor" hidden>%s</div></div></div></div>'
            % (''.join('<button type="button" role="tab" data-mtab="%s"%s aria-selected="%s"%s>%s</button>'
                       % (k, ' class="is-active"' if i == 0 else '', 'true' if i == 0 else 'false', '' if i == 0 else ' tabindex="-1"', t)
                       for i, (k, t) in enumerate([('buy', 'Хочу подключить сервис'), ('cert', 'Уже есть сертификат'), ('partner', 'Партнёрство')])),
               form_fields(modal=True), form_fields(modal=True, kind='ask'),
               # вкладка «Партнёрство»: те же формы, что на партнёрских страницах
               seg('Что вы хотите', 'who', [('sales', 'Продавать сервисы'), ('contractor', 'Выполнять услуги')], 'seg-2'),
               form_fields(kind='sales'), form_fields(kind='contractor')))


# ------------------------------------------------------------------ Предупреждение о cookie
def cookie_bar(demo=False):
    """Предупреждение о файлах cookie внизу экрана, на всех страницах (ставит build.py первым в .page: с клавиатуры до кнопки — один Tab).
    Скрыто в разметке; показывает app.js, пока посетитель не нажал «Понятно» (ответ помнит localStorage).
    demo=True — видимый пример для библиотеки компонентов, скрипт его не трогает."""
    return ('<section class="cookie" aria-label="Файлы cookie"%s><p>Сайт использует файлы cookie для статистики посещений. '
            'Подробнее в <a href="%s">политике обработки данных</a>.</p><button type="button" class="btn btn-primary btn-sm"%s>Понятно</button></section>'
            % ('' if demo else ' data-cookie hidden', L('privacy'), '' if demo else ' data-cookie-ok'))


def lead_form(title, text, bullets=None, service=None, id='form', alt=True, kind=None, email=None, fields=None, extra='', contact=None):
    """kind — вид формы из FORM_KINDS; email = (адрес, подпись) показывается вместо телефона;
    fields — дополнительные поля, по умолчанию из SERVICE_FIELDS; extra — готовый HTML ещё одного поля.
    Секция синяя, другой фон — словом (alt='night'; бирюзовую на страницах пробовали и отклонили 2026-12-23), без графики за текстом; поля прямо на фоне, без карточки (новый стиль, 2026-12-22): значения alt True и False со страниц не действуют."""
    # пункты — обычным текстом, продолжением подзаголовка, без галочек (решение пользователя 2026-12-25)
    if bullets:
        text = (text + ' ' if text else '') + ', '.join([bullets[0]] + [x[:1].lower() + x[1:] for x in bullets[1:]]) + '.'
    # contact = (значение, подпись) — свой контакт вместо телефона МСГ; False — без контакта (телефон есть в футере рядом)
    no_contact = contact is False
    contact = ('<a class="phone-big" href="#">%s</a><span class="caption">%s</span>' % contact if contact else
               '<a class="phone-big" href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span>' % (PHONE_TEL, PHONE)
               if not email else '<a class="phone-big" href="mailto:%s">%s</a><span class="caption">%s</span>' % (email[0], email[0], email[1]))
    inner = ('<div class="lead-sec"><div class="it-body"><h2>%s</h2>%s%s</div>'
             '<div class="form-wrap">%s</div></div>' % (title, '<p class="lead">%s</p>' % text if text else '', '' if no_contact else '<div class="phone-box">%s</div>' % contact, form_fields(service, kind=kind, fields=fields, extra=extra)))
    return sec(inner, id=id, alt=alt if isinstance(alt, str) else 'blue')


# ------------------------------------------------------------------ CTA
def cta(title, sub=None, button=None, phone=True, icon=None, id=None, alt=False, number=None):
    """Призыв к действию: значок, заголовок, подзаголовок и кнопки по центру карточки на подложке.
    Телефон — второй кнопкой рядом с главной (phone=False — без него); number — свой номер вместо телефона МСГ."""
    i = '<span class="ico">%s</span>' % icon if icon else ''
    s = '<p class="lead">%s</p>' % sub if sub else ''
    p = ('<a class="btn btn-secondary" href="tel:%s">%s</a>' % (re.sub(r'[^\d+]', '', number) if number else PHONE_TEL, number or PHONE)) if phone else ''
    return sec('<div class="cta">%s<h2>%s</h2>%s<div class="btns">%s%s</div></div>' % (i, title, s, button or '', p), id=id, alt=alt)


# ------------------------------------------------------------------ Как подключить и как пользоваться
BUY_STEPS = [('Оставьте заявку', 'Перезвоним в течение 30 минут в рабочее время.'),
             ('Обсудите условия', 'Расскажем, что входит, и назовём точную цену.'),
             ('Оплатите', 'Картой или через СБП, ссылку пришлёт менеджер.'),
             ('Получите сертификат', 'Он придёт на e-mail: номер, состав услуг и срок.')]
USE_STEPS = [('Позвоните или оставьте заявку', 'Колл-центр принимает обращения круглосуточно.'),
             ('Назовите данные', 'Номер сертификата, ФИО и телефон. Номер указан в письме, которое пришло после покупки.'),
             ('Получите помощь', 'Специалист позвонит, согласует время и решит вопрос.')]


def connect(service=None, buy=None, use=None, buy_btn='Оформить сервис', titles=('Подключить', 'Воспользоваться'), id='connect', alt=False, fields=None):
    """Две колонки в карточках: как купить сервис и как получить помощь по сертификату. В колонке заголовок, подзаголовок,
    вертикальные шаги и низ: кнопка заявки или «Получить помощь». Телефона с подписью в низу карточки нет (решение пользователя 2026-12-06):
    номер, если нужен, пишется в тексте."""
    return connect_cols([
        (titles[0], 'Если сертификата ещё нет', buy or BUY_STEPS, btn(buy_btn, '#', 'primary', M('buy', service, fields=fields))),
        (titles[1], 'Если сертификат уже есть', use or USE_STEPS, btn('Получить помощь', '#', 'secondary', M('cert', service)))],
        id=id, alt=alt, h=head('Как подключить и как пользоваться'))


def connect_cols(columns, h=None, id=None, alt=False):
    """«Две карточки» с шагами. columns = [(заголовок, подзаголовок, шаги, низ колонки html), ...]."""
    return two_cards([dict(title=t, sub=sub, steps=st, foot=foot) for t, sub, st, foot in columns], h=h, id=id, alt=alt)


def phone_box(number=None, caption='Круглосуточно, бесплатно по России'):
    """Телефон с подписью; по умолчанию телефон МСГ."""
    return ('<div class="phone-box"><a class="phone-big" href="tel:%s">%s</a><span class="caption">%s</span></div>'
            % (re.sub(r'[^\d+]', '', number) if number else PHONE_TEL, number or PHONE, caption))


# ------------------------------------------------------------------ Партнёрам
def partner_block(title, lead, points, id=None, alt=False, kicker='Для бизнеса', button=None, card=False):
    """Кнопка ведёт на «Стать партнёром по продажам»: там условия и форма. button — другая кнопка.
    card=True — блок в серой карточке, для белой секции. kicker=None — без надзаголовка."""
    # значок у выгоды не обязателен: без него только заголовок и описание (решение пользователя 2026-12-06)
    pts = ''.join('<div class="pt">%s<div><h3 class="h4">%s</h3><p>%s</p></div></div>'
                  % ('<span class="ico">%s</span>' % ic if ic else '', t, d) for ic, t, d in points)
    inner = ('<div class="partner%s"><div class="it-body">%s<h2>%s</h2>%s'
             '<div class="btns">%s</div></div><div class="grid">%s</div></div>'
             % (' partner-card' if card else '', '<p class="kicker">%s</p>' % kicker if kicker else '', title, '<p class="lead">%s</p>' % lead if lead else '', button or btn('Стать партнёром', L('sales')), pts))
    return sec(inner, id=id, alt=alt)


# ------------------------------------------------------------------ Наши партнёры
def partners_slider(title, lead, logos, id=None, alt=False, button=None):
    """Логотипы партнёров: сверху заголовок и подзаголовок, справа кнопка; под ними на всю ширину контента бесконечная лента
    логотипов без подложки (title, lead и button не заданы — секция без шапки, только лента), края ленты плавно уходят в цвет фона, при наведении лента останавливается. logos — (название,
    файл из shared/assets/logos без .svg, ширина в rem); лента дублируется для бесшовного цикла."""
    def group(hidden=False):
        items = ''.join('<div class="lg-logo"><img src="../shared/assets/logos/%s.svg" alt="%s" style="--w:%s"></div>' % (f, n, w) for n, f, w in logos)
        return '<div class="logos-group"%s>%s</div>' % (' aria-hidden="true"' if hidden else '', items)
    inner = '<div class="logos lg-run" aria-label="Логотипы партнёров"><div class="logos-track">%s%s</div></div>' % (group(), group(True))
    return sec(inner, id=id, alt=alt, h=head(title, lead, right=button) if title or lead or button else None)  # без шапки — только лента


# ------------------------------------------------------------------ Текст
def rich_text(html, id=None, alt=False):
    return sec('<div class="rich">%s</div>' % html, id=id, alt=alt)


# ------------------------------------------------------------------ Примечание (внутри текстовой секции)
def note_block(text, variant='info', link=None):
    i = I('info') if variant == 'info' else I('warning')
    lk = ' <a href="%s">%s</a>' % link if link else ''
    return '<div class="note%s"><span class="ico">%s</span><span>%s%s</span></div>' % (' warn' if variant == 'warn' else '', i, text, lk)


# ------------------------------------------------------------------ Элементы текста статьи (внутри rich_text)
# Вариант на странице article (шаблон новости и акции); в библиотеку — после утверждения пользователем.
def art_lead(text):
    """Лид: вступление крупнее обычного текста, первым в тексте статьи."""
    return '<p class="rich-lead">%s</p>' % text


def art_quote(text, who=None, role=None):
    """Цитата с подписью: имя и должность."""
    cap = '<figcaption><b>%s</b>%s</figcaption>' % (who, '<span>%s</span>' % role if role else '') if who else ''
    return '<figure class="rich-quote"><blockquote><p>%s</p></blockquote>%s</figure>' % (text, cap)


def article(html, id=None, alt=False):
    """Статья: колонка слева (текст не шире 800px, фото и видео на всю ширину колонки), справа «Содержание» из заголовков h2 —
    прилипает при прокрутке и подсвечивает раздел, который сейчас читают (app.js). Заголовкам h2 сборка даёт якоря a1, a2…"""
    toc, n = [], [0]

    def anchor(m):
        n[0] += 1
        toc.append('<li><a href="#a%d">%s</a></li>' % (n[0], re.sub('<[^>]+>', '', m.group(1))))
        return '<h2 id="a%d">%s</h2>' % (n[0], m.group(1))
    body = re.sub(r'<h2>(.*?)</h2>', anchor, html)
    side = '<nav class="art-toc" aria-label="Содержание"><p class="art-toc-h">Содержание</p><ul>%s</ul></nav>' % ''.join(toc) if toc else ''
    return sec('<div class="art"><div class="rich art-body">%s</div>%s</div>' % (body, side), id=id, alt=alt)


def art_figure(label, caption=None, ratio='16x9'):
    """Фото на всю ширину колонки статьи, подпись под ним. Вертикальное (ratio 3x4, 2x3, 9x16) — не выше 60% экрана, ширина по пропорции."""
    w, hh = (int(x) for x in ratio.split('x'))
    v = ' is-v' if hh > w else ''
    return '<figure class="rich-fig%s">%s%s</figure>' % (v, ph(label, ratio), '<figcaption>%s</figcaption>' % caption if caption else '')


def art_video(label, caption=None):
    """Видео 16:9 на всю ширину колонки статьи: заглушка с кнопкой play по центру, подпись под ним."""
    v = '<div class="ph r-16x9 rich-video" role="group" aria-label="Видео: %s">%s</div>' % (label.replace('"', '&quot;'), play_btn())
    return '<figure class="rich-fig">%s%s</figure>' % (v, '<figcaption>%s</figcaption>' % caption if caption else '')


def ann(bid, name, anchor, cfg=None):
    """Пометка секции библиотеки: название (кнопка над секцией) и якорь; bid — номер, пустой — без номера;
    cfg — JSON настроек окна (см. A и CFG в library/page.py)."""
    c = ' data-settings="%s"' % cfg.replace('&', '&amp;').replace('"', '&quot;') if cfg else ''
    i = '<span class="id">%s</span>' % bid if bid else ''
    return '<div class="ann" id="%s"%s><div class="wrap"><div class="ann-box">%s<b>%s</b></div></div></div>' % (anchor, c, i, name)
