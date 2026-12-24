# -*- coding: utf-8 -*-
"""Окно «Настройки» для демо секций: библиотека (library) и исходные блоки на демо-странице вариантов (lab).
Здесь же общие тексты-заглушки и демо секций, которые показываются на обеих страницах."""
import itertools
import json
import re

import themes
from demo import LOGOS
from blocks import I, M, ann, btn, accordion, img_cards, documents, head, stats, icon_cards, reviews, partners_slider, geography, gallery, cta

F = 'Заголовок секции до двух строк'
FL = 'Короткое пояснение к секции: одно-два предложения о том, что здесь находится и зачем пользователю это знать.'
FT = 'Короткое описание элемента в одну-две строки.'


# ---------- Настройки секций ----------
# У каждой секции одно демо и окно «Настройки» рядом с ярлыком. Сборка заранее собирает секцию во всех сочетаниях настроек,
# на странице видно одно сочетание, остальные скрыты (атрибут data-cfg); переключает их app.js. Фон — в том же окне.

def opt(label, key, options, when=None, default=None):
    """Настройка: options = [(значение, подпись), ...]; when = (ключ, [значения]) — показывать, только когда другая настройка такая;
    default — значение по умолчанию (иначе первое)."""
    return dict(label=label, key=key, options=[list(o) for o in options], when=list(when) if when else None,
                default=default or options[0][0])


def N(a, b):
    """Числовая настройка: варианты от a до b."""
    return [(str(i), str(i)) for i in range(a, b + 1)]


def _uniq(html, n):
    """id в скрытых сочетаниях делаем уникальными, иначе окошки и подписи полей ссылаются на первое."""
    for i in set(re.findall(r'\bid="([^"]+)"', html)):
        html = re.sub(r'(?<=["#])%s(?=")' % re.escape(i), '%s-v%d' % (i, n), html)
    return html


def CFG(settings, render):
    """Все сочетания настроек; первое (по умолчанию) видно, остальные скрыты.
    Настройка, скрытая условием when, в сочетании всегда со значением по умолчанию."""
    keys = [s['key'] for s in settings]
    by = {s['key']: s for s in settings}

    def on(s, st):  # условие проверяется по цепочке: настройка, от которой зависит эта, тоже должна быть видна
        return not s['when'] or (on(by[s['when'][0]], st) and st[s['when'][0]] in s['when'][1])
    combos = [dict(zip(keys, c)) for c in itertools.product(*[[o[0] for o in s['options']] for s in settings])]
    combos = [st for st in combos if all(on(s, st) or st[s['key']] == s['default'] for s in settings)]
    combos.sort(key=lambda st: any(st[s['key']] != s['default'] for s in settings))  # сочетание по умолчанию — первым
    out = []
    for st in combos:
        html = render(**st)
        if out:
            html = _uniq(html, len(out))
        attr = ' data-cfg="%s"%s' % ('|'.join('%s=%s' % (k, st[k]) for k in keys), ' hidden' if out else '')
        out.append(re.sub(r'^\s*<\w+', lambda m: m.group(0) + attr, html, count=1))
    return ''.join(out)


def _fields(items):
    """Поля секции для окна «Настройки»: строка — поле ('Заголовок*' — обязательное), (название, [поля]) — группа полей
    (поля карточки, тарифа). В JSON: [название, обязательное, [поля группы]]."""
    out = []
    for it in items or []:
        if isinstance(it, tuple):
            out.append([it[0], False, _fields(it[1])])
        else:
            out.append([it.rstrip('*'), it.endswith('*'), []])
    return out


def cfg_block(anchor, title, settings, render, bg=True, info=None):
    """Пометка с окном «Настройки» и секция во всех сочетаниях настроек (см. CFG).
    info = (поля, поведение): поля — список для _fields, поведение — список фраз; окно показывает их под настройками.
    bg — выбор фона: все темы из shared/themes.py; False — без выбора."""
    settings = list(settings)
    fields, about = info or ([], [])
    cfg = json.dumps(dict(settings=settings, bg=themes.options() if bg else [], fields=_fields(fields), about=list(about)), ensure_ascii=False)
    return ann('', title, anchor, cfg) + CFG(settings, render)


# ---------- Демо секций, общие для библиотеки и демо-страницы вариантов ----------
def accordion_demo():
    """«Аккордеон»: (настройки, render)."""
    body = '<p>%s %s</p><h3>Входит</h3><ul><li>Пункт</li><li>Пункт</li></ul><h3>Не входит</h3><ul><li>Пункт</li></ul>' % (FL, FT)
    det = ['Группа', ('Заголовок пункта', 'Подзаголовок пункта', body), ('Заголовок пункта', 'Подзаголовок пункта', body), ('Заголовок пункта без подзаголовка', FL),
           'Группа', ('Заголовок пункта', 'Подзаголовок пункта', body), ('Заголовок пункта', FL)]
    det = [d if isinstance(d, str) or len(d) == 2 else (None,) + d for d in det]
    # кнопка, ссылка и подзаголовок — контент: заполняются или нет на усмотрение редактора, отдельной настройки нет
    return ([], lambda: accordion(det, F, FL, link='<a class="link-more" href="#">Ссылка на раздел <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>',
                                  ask=btn('Действие'), note='Сноска к списку.'))


DOCS_DEMO = [dict(type=t, title=n, size=z, date=d) for t, n, z, d in
             [('PDF', 'Название документа', '320 КБ', '01.09.2026'), ('XLSX', 'Название таблицы', '1,2 МБ', '15.08.2026'),
              ('DOCX', 'Название документа', '86 КБ', '20.07.2026'), ('PPTX', 'Название презентации', '4,6 МБ', '03.06.2026'),
              ('ZIP', 'Название архива', '12,8 МБ', '28.05.2026')]]


def stats_demo():
    """«Цифры»: (настройки, render). Настроек нет: заголовок, подзаголовок и сноска — поля, выводятся, если заполнены."""
    figs = [('000+', 'подпись к значению'), ('00/0', 'подпись к значению'), ('0,0', 'подпись к значению'), ('00 000', 'подпись к значению')]
    return [], lambda: stats(figs, id='s-stats', note='Источник данных.', h=head(F, FL))


def documents_demo():
    """«Документы»: (настройки, render). Настроек нет."""
    return [], lambda: documents(DOCS_DEMO, h=head(F, FL))


def img_cards_demo():
    """«Карточки с фото»: (настройки, render). Сколько в ряду, решает ширина секции. Карточка всегда вертикальная."""
    cards6 = [dict(img='изображение карточки, 3:2', title='Заголовок карточки', desc=FT, price='от 0 000 ₽ <small>/ на 1 год</small>', href='#'),
              dict(img='изображение карточки, 3:2', title='Заголовок карточки', text=FT, href='#', links=[('Ссылка', '#', '0 000 ₽')] * 3),
              dict(img='изображение карточки, 3:2', until='До 00 месяца', title='Заголовок карточки', text=FT, href='#'),
              dict(img='изображение карточки, 3:2', date='0 месяца 0000', topic='Тема', title='Заголовок карточки', text=FT, href='#'),
              dict(img='изображение карточки, 3:2', title='Заголовок карточки', notes=[('Заголовок пункта', FL), ('Заголовок пункта', FT)], cost='0 000 ₽')]
    return ([opt('Фильтр по темам', 'filter', [('no', 'нет'), ('yes', 'есть')])],
            lambda filter: img_cards(cards6 if filter == 'no' else [dict(c, topic='Тема %d' % (i % 2 + 1)) for i, c in enumerate(cards6)],
                                     note='Сноска под карточками.', filter=filter == 'yes',
                                     h=head(F, FL, right='<a class="link-more" href="#">Ссылка справа <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>')))


TEL = '+7 000 000-00-00'  # демо обезличено: свой телефон вместо номера МСГ


def icon_cards_demo():
    """«Карточки с иконкой»: (настройки, render). Настроек нет: шапка всегда сверху, карточки на подложке, колонок по числу карточек (до 4)."""
    items = [dict(ico=I('build'), title='Заголовок карточки', text=FT),
             dict(ico=I('bolt'), title='Заголовок карточки', list=['Пункт', 'Пункт', 'Пункт']),
             dict(ico=I('call'), title='Заголовок карточки', value='<a href="#">%s</a>' % TEL, text=FT, links=[('Ссылка', '#')]),
             dict(ico=I('domain'), title='Заголовок карточки', text=FT, href='#'),
             dict(ico=I('star'), title='Заголовок карточки', text=FT, button=btn('Действие', '#', 'secondary')),
             dict(ico=I('search'), title='Заголовок карточки', list=['Пункт', 'Пункт', 'Пункт'])]
    # справа от заголовка столбиком: сверху ссылка, под ней кнопка, по правому краю
    acts = '<div class="btns">%s%s</div>' % ('<a class="link-more" href="#">Текстовая ссылка <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>', btn('Кнопка', '#', 'secondary'))
    return [], lambda: icon_cards(items, h=head(F, FL, right=acts), img='изображение объекта, 21:9', note='Сноска под карточками.', id='ic-demo')


def reviews_demo():
    """«Отзывы»: (настройки, render)."""
    texts = ['Мастер приехал в день обращения, за час заменил смеситель и убрал за собой. Ничего не доплачивал',
             'Позвонил ночью, оператор ответил сразу. Через сорок минут эвакуатор уже был на месте',
             'Юрист разобрал договор по видеосвязи и подсказал, что исправить до подписания. Всё объяснил понятным языком',
             'Заявку оформил за пару минут. Эксперт пришёл вовремя и прислал подробный отчёт на следующий день']
    return [], lambda: reviews([('Имя Фамилия', 'Город', 'Услуга', t, 'месяц 2026') for t in texts], F, FL)


def partners_demo():
    """«Логотипы»: (настройки, render)."""
    return [], lambda: partners_slider(F, FL, LOGOS, button=btn('Действие'))


GEO_DEMO = [('Первая услуга', ['Город %d' % i for i in range(1, 25)]), ('Вторая услуга', ['Город %d' % i for i in range(1, 61)])]


def geography_demo():
    """«Список городов»: (настройки, render)."""
    return ([opt('Поле «Ваш город»', 'search', [('yes', 'есть'), ('no', 'нет')])],
            lambda search: geography(GEO_DEMO, F, FL, note='Примечание к списку.', search=search == 'yes', button=btn('Действие', '#', 'secondary'),
                                     pick=btn('Заявка', '#', 'primary', M('buy', fields=['city']), sm=True) if search == 'yes' else None))


GAL_DEMO = [('изображение галереи %d, 3:2' % i, 'Подпись к изображению') for i in range(1, 7)]


def gallery_demo():
    """«Галерея»: (настройки, render). Настроек нет: 4 и больше изображений — слайдер на всю ширину экрана, 3 и меньше — сетка."""
    return [], lambda: gallery(GAL_DEMO, h=head(F, FL))


def cta_demo():
    """«Призыв к действию»: (настройки, render). Настроек нет: телефон — второй кнопкой рядом с главной."""
    return [], lambda: cta('Призыв к действию в одну строку', FT, btn('Действие'), icon=I('chat'), number=TEL)
