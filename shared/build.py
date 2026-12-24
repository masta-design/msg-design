# -*- coding: utf-8 -*-
"""Сборка дизайна: для каждой страницы берёт design/<папка>/page.py и пишет design/<папка>/index.html.

Запуск: python design/shared/build.py
(в Claude Code запускается сам после правки файлов дизайна — хук в .claude/settings.json)
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DESIGN = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import blocks as B  # noqa: E402
from common import C, L, header, footer  # noqa: E402
from typo import nbsp  # noqa: E402
from section_names import name_sections  # noqa: E402
from demo import NEWS, OFFERS_CLIENTS  # noqa: E402

# (папка, функция в page.py, заголовок вкладки, активный пункт меню, хлебные крошки)
SVC = lambda *more: C(('Наши сервисы', L('services')), ('Сервисы для недвижимости', L('realty')), *more)
GRP = lambda key, group, title: C(('Наши сервисы', L('services')), (group, L(key)), (title, None))
PAGES = [
    ('home', 'p_main', 'Главная', '', lambda: ''),
    ('our-services', 'p_services', 'Наши сервисы', 'services', lambda: C(('Наши сервисы', None))),
    ('real-estate', 'p_realty', 'Сервисы для недвижимости', 'services', lambda: C(('Наши сервисы', L('services')), ('Сервисы для недвижимости', None))),
    ('home-service', 'p_home', 'Домовой сервис', 'services', lambda: SVC(('Домовой сервис', None))),
    ('checkup', 'p_checkup', 'Чекап недвижимости', 'services', lambda: SVC(('Чекап недвижимости', None))),
    ('acceptance', 'p_acceptance', 'Приёмка от застройщика', 'services', lambda: SVC(('Приёмка от застройщика', None))),
    ('appraisal', 'p_appraisal', 'Оценка недвижимости', 'services', lambda: SVC(('Оценка недвижимости', None))),
    ('auto', 'p_auto', 'Сервисы для авто', 'services', lambda: C(('Наши сервисы', L('services')), ('Сервисы для авто', None))),
    ('roadside', 'p_roadside', 'Техпомощь на дороге', 'services', lambda: GRP('auto', 'Сервисы для авто', 'Техпомощь на дороге')),
    ('auto-lawyer', 'p_lawyer', 'Автоюрист', 'services', lambda: GRP('auto', 'Сервисы для авто', 'Автоюрист')),
    ('auto-mechanic', 'p_mechanic', 'Консультация автомеханика', 'services', lambda: GRP('auto', 'Сервисы для авто', 'Консультация автомеханика')),
    ('accident-commissioner', 'p_commissioner', 'Аварийный комиссар', 'services', lambda: GRP('auto', 'Сервисы для авто', 'Аварийный комиссар')),
    ('drive-benefit', 'p_drive', 'Рули с выгодой', 'services', lambda: GRP('auto', 'Сервисы для авто', 'Рули с выгодой')),
    ('tires-wheels', 'p_tires', 'Гарантия на шины и диски', 'services', lambda: GRP('auto', 'Сервисы для авто', 'Гарантия на шины и диски')),
    ('life', 'p_life', 'Сервисы для жизни', 'services', lambda: C(('Наши сервисы', L('services')), ('Сервисы для жизни', None))),
    ('financial-defender', 'p_fin', 'Финансовый защитник', 'services', lambda: GRP('life', 'Сервисы для жизни', 'Финансовый защитник')),
    ('multi-protection', 'p_multi', 'МультиЗащита', 'services', lambda: GRP('life', 'Сервисы для жизни', 'МультиЗащита')),
    ('personal-expert', 'p_expert', 'Личный эксперт для самозанятых', 'services', lambda: GRP('life', 'Сервисы для жизни', 'Личный эксперт для самозанятых')),
    ('legal', 'p_legal', 'Юридическая помощь', 'services', lambda: GRP('life', 'Сервисы для жизни', 'Юридическая помощь')),
    ('how-to-get', 'p_howto', 'Как получить сервис', 'clients', lambda: C(('Как получить сервис', None))),
    ('faq', 'p_faq', 'Вопросы и ответы', 'clients', lambda: C(('Вопросы и ответы', None))),
    ('sales-partner', 'p_sales', 'Стать партнёром по продажам', 'partners', lambda: C(('Стать партнёром по продажам', None))),
    ('contractor', 'p_contractor', 'Стать исполнителем услуг', 'partners', lambda: C(('Стать исполнителем услуг', None))),
    ('contacts', 'p_contacts', 'Контакты', 'info', lambda: C(('Контакты', None))),
    ('legal-info', 'p_docs', 'Правовая информация и документы', 'info', lambda: C(('Правовая информация и документы', None))),
    ('about', 'p_about', 'О компании', 'about', lambda: C(('О компании', None))),
    ('news', 'p_news', 'Новости', 'info', lambda: C(('Новости', None))),
    ('article', 'p_article', NEWS[0]['title'], 'info', lambda: C(('Новости', L('news')), ('Статья', None))),
    ('promo', 'p_promo', 'Акции', 'promo', lambda: C(('Акции', None))),
    ('promo-article', 'p_offer', OFFERS_CLIENTS[0]['title'], 'promo', lambda: C(('Акции', L('promo')), ('Акция', None))),
    ('library', 'p_blocks', 'Библиотека секций', '', lambda: C(('Библиотека секций', None))),
    ('components', 'p_components', 'Библиотека компонентов', '', lambda: C(('Библиотека компонентов', None))),
    ('consent', 'p_consent', 'Согласие на обработку персональных данных', '', lambda: C(('Согласие на обработку персональных данных', None))),
    ('privacy', 'p_privacy', 'Политика обработки персональных данных', '', lambda: C(('Политика обработки персональных данных', None))),
    ('stub', 'p_stub', 'Страница не найдена', '', lambda: C(('Страница не найдена', None))),
    ('lab', 'p_lab', 'Демо-страница вариантов', '', lambda: C(('Демо-страница вариантов', None))),
]

FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&family=Tektur:wght@500&display=swap" rel="stylesheet">'
        # иконки Google Material Symbols, стиль Sharp (Apache 2.0): в дизайне — шрифт Google Fonts, <i class="ms" data-i="имя"> (глиф рисует ::before);
        # в вёрстке — свой SVG-спрайт только с нужными иконками
        '<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Sharp:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200&display=block" rel="stylesheet">')
HEAD = ('<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
        '<meta name="robots" content="noindex">')


def load(folder):
    spec = importlib.util.spec_from_file_location('page_' + folder.replace('-', '_'), os.path.join(DESIGN, folder, 'page.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def build_css():
    """Склеивает части из shared/styles/ по порядку имён в assets/styles.css (порядок важен для каскада)."""
    src = os.path.join(HERE, 'styles')
    import scale
    import themes
    themes.write(src)  # палитра, роли и темы фона → styles/00-themes.css; при слабом контрасте сборка останавливается
    scale.write(src)  # глобальные размеры (текст, заголовки, цифры, отступы) → styles/00-tokens.css
    parts = sorted(f for f in os.listdir(src) if f.endswith('.css'))
    css = ''.join(open(os.path.join(src, f), encoding='utf-8').read() for f in parts)
    css = css.replace('@charset "utf-8";\n', '')  # @charset действует только в самом начале файла
    with open(os.path.join(HERE, 'assets', 'styles.css'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('@charset "utf-8";\n/* Собрано из shared/styles/*.css командой build.py — не править этот файл руками. */\n' + css)


def build():
    build_css()
    # временная демо-страница вариантов собирается и публикуется, только когда в ней есть варианты (.lab-var)
    import common
    common.SHOW_LAB = 'class="lab-var' in load('lab').p_lab()
    pages = [p for p in PAGES if p[0] != 'lab' or common.SHOW_LAB]
    for folder, fn, title, active, crumbs in pages:
        content = getattr(load(folder), fn)()
        cr = crumbs()
        hdr = header(active, folder)
        if content.startswith('<section class="hero hero-d'):
            # страница начинается с hero D (фото на всю ширину): шапка лежит поверх фото, пока страница не прокручена
            light = any('class="hd-photo" data-theme="%s"' % t in content for t in ('white', 'light', 'aqua'))  # светлый первый экран: шапка обычных цветов
            hdr = hdr.replace('<header class="hx">', '<header class="hx hx-over%s">' % (' on-light' if light else ''), 1)
            if cr:  # крошки ставим на фото, а не белой полосой над ним
                content = content.replace('<div class="hd-text">', cr.replace('class="wrap crumbs"', 'class="crumbs hd-crumbs"') + '<div class="hd-text">', 1)
                cr = ''
        page = B.no_dot('<div class="page" data-page="%s">%s%s%s<main>%s</main>%s</div>'
                        % (folder, B.cookie_bar(), hdr, cr, content, footer(active, folder)))
        html = ('<!doctype html><html lang="ru"><head>%s<title>%s — МСГ</title>%s'
                '<link rel="stylesheet" href="../shared/assets/styles.css"></head>'
                '<body>%s<script charset="utf-8" src="../shared/assets/app.js"></script></body></html>\n'
                # у полей формы на странице и в окне заявки одинаковые имена: unique_ids нумерует повторы id
                % (HEAD, title, FONT, name_sections(B.unique_ids(nbsp(page) + nbsp(B.no_dot(B.modal_html()))))))
        if 'data-cities="' in html:  # длинные списки городов — отдельным файлом данных до app.js
            html = html.replace('<script charset="utf-8" src="../shared/assets/app.js">',
                                '<script charset="utf-8" src="../shared/assets/cities.js"></script><script charset="utf-8" src="../shared/assets/app.js">', 1)
        with open(os.path.join(DESIGN, folder, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(html)
    with open(os.path.join(DESIGN, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
                '<meta http-equiv="refresh" content="0; url=home/index.html"><title>МСГ — дизайн</title></head>'
                '<body><a href="home/index.html">Открыть дизайн</a></body></html>\n')
    write_cities()
    print('ok:', ', '.join(p[0] for p in pages) + ('' if common.SHOW_LAB else ' (lab пропущена: вариантов нет)'))


def write_cities():
    """Списки городов из geography(..., data=...) → assets/cities.js (window.MSG_CITIES). Обычный скрипт, а не JSON через fetch:
    дизайн открывают и как файл, без сервера. Неразрывные пробелы — как в тексте страниц."""
    import json
    data = {k: [nbsp(c) for c in v] for k, v in sorted(B.CITY_DATA.items())}
    with open(os.path.join(HERE, 'assets', 'cities.js'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('/* Списки городов для секции «Где доступна услуга» (geography). Собрано build.py из shared/cities.py — не править руками. */\n'
                'window.MSG_CITIES = %s;\n' % json.dumps(data, ensure_ascii=False, separators=(',', ':')))


if __name__ == '__main__':
    build()
