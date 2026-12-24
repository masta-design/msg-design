# -*- coding: utf-8 -*-
"""Цветовая схема: палитра бренда → роли → темы фона. Единственное место, где цвета заданы числом.

Как устроено:
1. BRAND — цвета брендбука, TINTS — их оттенки (тот же тон светлее или темнее) и цвета ошибки и успеха. В стилях это --c-<имя>.
2. ROLES — роль: зачем цвет нужен (фон, текст, ссылка, кнопка, поле, логотип…). Компоненты знают только роли, --<роль>.
3. THEMES — пять фонов секции; каждый даёт цвет всем ролям. Любая секция работает на любом фоне, потому что берёт цвет по роли.
4. Плашки внутри секции — тоже роли: data-theme="accent" (одна выделенная вещь: номер шага, выделенная карточка «Сравнения»)
   и "panel" (ряд тёмных карточек: отзывы). Они сами выбирают цвет, который не сливается с фоном секции (PLATES).
   Карточка со своим цветом (theme= в данных) на секции того же цвета меняется на соседний (SAME).
5. PAIRS — какие роли встречаются друг на друге. Сборка считает контраст каждой пары в каждой теме по APCA и останавливается, если он ниже нормы.

Новый фон — столбец в THEMES, новая роль — строка в ROLES. Сборка пишет styles/00-themes.css, его руками не править.
"""
import os

BRAND = {'white': '#FFFFFF', 'grey': '#EDEDED', 'grey-2': '#C9C9C9', 'aqua': '#3FFFF3', 'blue': '#3900DB', 'navy': '#0C1C3F'}
TINTS = {
    'grey-3': '#DBDBDB',                                                        # между двумя серыми брендбука
    'aqua-light': '#A6FFFA',                                                    # бирюзовый светлее: наведение
    'blue-deep': '#2D07B7',                                                     # синий темнее: карточка и поле на синем, наведение
    'navy-2': '#1F2E4E', 'navy-3': '#16294F', 'navy-4': '#1C3068',              # тёмно-синий светлее: карточка, место под фото, рисунок на нём
    'slate': '#4A5678', 'slate-2': '#5A6688', 'slate-dark': '#2C4163',          # тёмно-синий для второго текста: на светлом, в меню, на бирюзовом
    'steel': '#7A85A0', 'steel-2': '#6F7FA8', 'mist': '#B4BFDA',                # рамки полей на светлом и тёмном; второй текст на тёмном
    'red': '#C8102E', 'red-dark': '#A30A24', 'red-light': '#FFB8C4',
    'green': '#0B7A4B', 'green-dark': '#075C38', 'green-light': '#7DF5C0',
}

# тема: ключ → (подпись в «Настройках» библиотеки, значение alt= в blocks.py)
NAMES = [('white', 'белый', 'alt'), ('light', 'серый', ''), ('aqua', 'бирюзовый', 'aqua'), ('blue', 'синий', 'blue'), ('night', 'тёмно-синий', 'night')]

# роль: (что это, белая, серая, бирюзовая, синяя, тёмно-синяя). 'navy 14%' — цвет палитры с прозрачностью
ROLES = {
    'surface':        ('фон секции',                          'white', 'grey', 'aqua', 'blue', 'navy'),
    'card':           ('карточка на фоне',                    'grey', 'white', 'white', 'blue-deep', 'navy-2'),
    'text':           ('текст и заголовки',                   'navy', 'navy', 'navy', 'white', 'white'),
    'text-2':         ('второстепенный текст',                'slate', 'slate', 'slate-dark', 'grey', 'mist'),
    'link':           ('ссылка, иконка, крупная цифра',       'blue', 'blue', 'blue', 'aqua', 'aqua'),
    'action':         ('главная кнопка',                      'blue', 'blue', 'blue', 'aqua', 'aqua'),
    'action-hover':   ('главная кнопка: наведение',           'blue-deep', 'blue-deep', 'blue-deep', 'aqua-light', 'aqua-light'),
    'on-action':      ('текст на главной кнопке',             'white', 'white', 'white', 'navy', 'navy'),
    'action-2':       ('вторая кнопка',                       'grey', 'white', 'white', 'white', 'white'),
    'action-2-in':    ('вторая кнопка внутри карточки',       'white', 'grey', 'grey', 'white', 'white'),
    'action-2-hover': ('вторая кнопка: наведение',            'grey-3', 'grey-3', 'grey-3', 'grey-3', 'grey-2'),
    'on-action-2':    ('текст на второй кнопке',              'blue', 'blue', 'navy', 'blue', 'navy'),
    'input':          ('поле формы на фоне секции',           'grey', 'white', 'white', 'blue-deep', 'navy-2'),
    'input-hint':     ('подсказка в поле формы',              'slate', 'slate', 'slate-dark', 'grey-2', 'grey-2'),
    'control':        ('рамка поля, пустая часть шкалы',      'steel', 'steel', 'slate-dark', 'grey-2', 'steel-2'),
    'line':           ('разделитель',                         'navy 14%', 'navy 14%', 'navy 20%', 'white 24%', 'white 18%'),
    'focus':          ('рамка фокуса',                        'blue', 'blue', 'navy', 'aqua', 'aqua'),
    'error':          ('ошибка',                              'red', 'red', 'red-dark', 'red-light', 'red-light'),
    'success':        ('успех',                               'green', 'green', 'green-dark', 'green-light', 'green-light'),
    'pattern':        ('паттерн и крупная М',                 'blue', 'blue', 'blue', 'blue-deep', 'blue'),
    'pattern-card':   ('паттерн на цветной карточке',         'blue', 'blue', 'blue', 'white', 'aqua'),
    'ph':             ('место под фото',                      'grey-2', 'grey-2', 'navy', 'blue-deep', 'navy-3'),
    'ph-line':        ('рисунок на месте под фото',           'grey-3', 'grey-3', 'navy-4', 'aqua', 'blue'),
    'cover':          ('место под фото первого экрана',       'navy', 'navy', 'navy', 'navy', 'navy-3'),
    'cover-line':     ('рисунок на нём',                      'navy-4', 'navy-4', 'navy-4', 'navy-4', 'blue'),
}
# роли, которые не цвет: одноцветный логотип (файлы тёмно-синие; на тёмном фоне — белые) и вид системных частей поля
MONO, INVERT = 'none', 'brightness(0) invert(1)'
EXTRA = {'mono': (MONO, MONO, MONO, INVERT, INVERT), 'scheme': ('light', 'light', 'light', 'dark', 'dark')}

# плашка-роль: цвет на любой секции и исключения {фон секции: цвет плашки}
PLATES = {'accent': ('blue', {'blue': 'aqua'}), 'panel': ('blue', {'blue': 'night'})}
# карточка того же цвета, что секция, → какой становится
SAME = {'white': 'light', 'light': 'white', 'aqua': 'blue', 'blue': 'aqua', 'night': 'aqua'}

# что на чём стоит: (верхняя роль, нижние роли, наименьший контраст Lc по APCA; решение пользователя 2026-12-23, WCAG не используем).
# 75 — основной текст, 60 — второй текст, ссылки, кнопки, сообщения, 30 — рамки и знаки
PAIRS = [
    ('text', ('surface', 'card', 'input'), 75), ('text-2', ('surface', 'card', 'input'), 60), ('link', ('surface', 'card'), 60),
    ('on-action', ('action', 'action-hover'), 60), ('on-action-2', ('action-2', 'action-2-in', 'action-2-hover'), 60),
    ('input-hint', ('input',), 60), ('error', ('surface', 'card', 'input'), 60), ('success', ('surface', 'card'), 60),
    ('action', ('surface', 'card'), 30), ('control', ('surface',), 30), ('focus', ('surface', 'card'), 30),
]

KEYS = [n[0] for n in NAMES]
PALETTE = dict(BRAND, **TINTS)
# где тема действует: атрибут data-theme и то, что задано без него. Основной фон страниц — серый; белые — секция .alt, полоса с ценой, окна и меню поверх страницы
BASE = {'white': ['.sec.alt:not([data-theme])', '[data-theme=white]', '.form-card', '.hd-bar', '.hx-drop', '.hx-cont', '.hx-mnav', '.hx-s-in', '.search-drop', '.modal-box', '.cookie'],
        'light': [':root', '[data-theme=light]'],
        'aqua': ['[data-theme=aqua]'], 'blue': ['[data-theme=blue]'], 'night': ['[data-theme=night]', '[data-theme=deep]']}
# секция этой темы (предок плашки или карточки); у белой и серой секции атрибута нет
IN = {'white': '.sec.alt:not([data-theme]) > .wrap', 'light': '.sec:not(.alt,[data-theme]) > .wrap',
      'aqua': '.sec[data-theme=aqua]', 'blue': ':is(.sec,.cmp-th)[data-theme=blue]', 'night': '.sec[data-theme=night]'}  # .cmp-th — примеры в библиотеке компонентов

# шапка и крошки над первым экраном со своим фоном (hero A и C) — той же темы; прилипшая при прокрутке шапка — цвета страницы
TOP = ':is(.hx:not(.is-stuck),.crumbs):has(~ main > .hero[data-theme=%s]:first-child)'


def options():
    """Варианты фона для окна «Настройки» библиотеки."""
    return [[alt, name] for _, name, alt in NAMES]


def value(v):
    """'navy' → var(--c-navy); 'navy 14%' → тот же цвет с прозрачностью."""
    name, _, a = v.partition(' ')
    assert name in PALETTE, 'нет цвета в палитре: ' + name
    return 'color-mix(in srgb,var(--c-%s) %s,transparent)' % (name, a) if a else 'var(--c-%s)' % name


def _rgb(v, under=None):
    name, _, a = v.partition(' ')
    c = [int(PALETTE[name][i:i + 2], 16) for i in (1, 3, 5)]
    if not a:
        return c
    k = float(a[:-1]) / 100
    return [x * k + y * (1 - k) for x, y in zip(c, under)]


def contrast(top, under):
    """Контраст APCA (0.0.98G-4g), Lc: 0 — цвета сливаются, около 106 — чёрный на белом. Порядок важен: сначала текст, потом фон.
    Знак (светлое на тёмном — минус) отброшен."""
    def lum(c):
        y = sum(k * (x / 255) ** 2.4 for k, x in zip((.2126729, .7151522, .0721750), c))
        return y + (.022 - y) ** 1.414 if y < .022 else y
    t, b = lum(top), lum(under)
    if abs(b - t) < .0005:
        return 0
    s = (b ** .56 - t ** .57 if b > t else t ** .62 - b ** .65) * 1.14
    return 0 if s < .1 else (s - .027) * 100


def check():
    """Пары ролей, у которых контраст ниже нормы: список строк (пустой — всё в порядке)."""
    bad = []
    for i, t in enumerate(KEYS, 1):
        base = _rgb(ROLES['surface'][i])
        for top, unders, need in PAIRS:
            for u in unders:
                bg = _rgb(ROLES[u][i], base)
                r = contrast(_rgb(ROLES[top][i], bg), bg)
                if r < need:
                    bad.append('%s: --%s на --%s — Lc %.1f, нужно %g' % (t, top, u, r, need))
    return bad


def css():
    sel = {k: v + [TOP % k] for k, v in BASE.items()}
    for plate, (default, exc) in PLATES.items():
        sel[default].append('[data-theme=%s]' % plate)
        for sec, to in exc.items():
            sel[to].append('%s [data-theme=%s]' % (IN[sec], plate))
    for k, to in SAME.items():
        sel[to].append('%s [data-theme=%s]:not(.cmp-th)' % (IN[k], k))
    out = ['/* Создано сборкой из shared/themes.py — не править руками: палитра, роли и темы меняются там. */',
           '/* Палитра: первая строка — цвета брендбука, вторая — их оттенки. В стилях компонентов брать роли (ниже), а не палитру. */',
           ':root{' + ' '.join('--c-%s:%s;' % x for x in BRAND.items()), '  ' + ' '.join('--c-%s:%s;' % x for x in TINTS.items()) + '}',
           '/* Роли: ' + '; '.join('%s — %s' % (r, v[0]) for r, v in ROLES.items()) + '; mono — фильтр одноцветного логотипа; scheme — вид системных частей поля. */']
    for i, (k, name, _) in enumerate(NAMES):
        out.append('/* %s */' % name)
        out.append(',\n'.join(sel[k]) + '{\n  ' + ' '.join('--%s:%s;' % (r, value(v[i + 1])) for r, v in ROLES.items())
                   + ' ' + ' '.join('--%s:%s;' % (r, v[i]) for r, v in EXTRA.items()) + '}')
    return '\n'.join(out) + '\n'


def write(styles_dir):
    bad = check()
    if bad:
        raise SystemExit('Цветовая схема (shared/themes.py), мало контраста:\n  ' + '\n  '.join(bad))
    path = os.path.join(styles_dir, '00-themes.css')
    new = css()
    if not os.path.exists(path) or open(path, encoding='utf-8').read() != new:
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(new)
