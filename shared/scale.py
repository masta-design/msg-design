# -*- coding: utf-8 -*-
"""Глобальные настройки размеров: текст, заголовки, крупные цифры, отступы, плотность строк, ширины.

Все числа — в блоке НАСТРОЙКИ ниже (в px, кроме коэффициентов и процентов). Сборка (build.py) считает из них
плавные формулы clamp(…vw + …rem) и пишет styles/00-tokens.css — его руками не править.
Значения можно подбирать на живой странице: панель настроек на локальном сервере дизайна (только локально,
в git и на Pages её нет); кнопка «Сохранить» в панели переписывает блок НАСТРОЙКИ и запускает сборку.

Как считаются размеры:
- заголовки: уровень = база × коэффициент^ступень (h4 — ступень 0, h3 — 1, h2 — 2, h1 — 4); база и коэффициент
  свои на узком и широком экране (SCREEN), между ними плавно, шире — не растут;
- крупные цифры: пары «узкий / широкий экран» из NUM, умноженные на NUM_MUL, плавно в тех же пределах SCREEN;
- отступы --sp-N: на широком экране N × SPACE_MUL, на узком (N × SPACE_MOBILE[0] + SPACE_MOBILE[1]) × SPACE_MUL,
  плавно в пределах SCREEN_SPACE (нижняя точка 768px: иначе на ноутбуках отступы почти не уменьшаются);
- крупный текст --fs-l: TEXT_L, плавно в пределах SCREEN_SPACE;
- высота строки = размер шрифта + добавка LEADING… (чем крупнее текст, тем плотнее строки).
"""
import os, re

# ---- НАСТРОЙКИ (панель сохраняет сюда) ----
ROOT = 100  # масштаб всего сайта, %: размер 1rem от шрифта браузера (100 — 16px)
SCREEN = [360, 1680]  # px: ширины экрана, между которыми плавно меняются заголовки и крупные цифры
SCREEN_SPACE = [768, 1680]  # px: ширины экрана, между которыми плавно меняются отступы и крупный текст
TEXT_S = 14  # px: мелкий текст --fs-s
TEXT_M = 16  # px: основной текст --fs-m
TEXT_L = [16, 18]  # px: крупный текст --fs-l (лид, подзаголовки): на узком и широком экране
HEAD_BASE = [18, 20]  # px: база шкалы заголовков (размер h4) на узком и широком экране
HEAD_RATIO = [1.155, 1.32]  # коэффициент шкалы заголовков на узком и широком экране
NUM_MUL = 1  # множитель всех крупных цифр (номера шагов, цифры компании, цены, телефоны)
SPACE_MUL = 1  # множитель всех отступов --sp-N
SPACE_MOBILE = [0.5, 4]  # отступ на узком экране = N × первое + второе (px)
LEADING = 8  # px: добавка к высоте строки обычного и крупного текста
LEADING_S = 6  # px: добавка у мелкого текста
LEADING_H = 8  # px: добавка у заголовков и крупных цифр
LEADING_NARROW = 4  # px: добавка у текста в самой узкой колонке
WRAP = 1600  # px: ширина контента
MEASURE = 65  # знаков: наибольшая длина строки длинного текста
# ---- конец настроек ----

# поля панели: имя, подпись, группа, мин, макс, шаг
FIELDS = [
    ('ROOT', 'Масштаб сайта, %', 'Общее', 80, 120, 1),
    ('SCREEN', 'Плавность заголовков и цифр: экран от / до, px', 'Общее', 320, 1920, 8),
    ('SCREEN_SPACE', 'Плавность отступов и крупного текста: экран от / до, px', 'Общее', 320, 1920, 8),
    ('TEXT_S', 'Мелкий текст, px', 'Текст', 12, 16, 0.5),
    ('TEXT_M', 'Основной текст, px', 'Текст', 14, 20, 0.5),
    ('TEXT_L', 'Крупный текст: узкий / широкий экран, px', 'Текст', 14, 24, 0.5),
    ('HEAD_BASE', 'База шкалы (h4): узкий / широкий экран, px', 'Заголовки', 14, 28, 0.5),
    ('HEAD_RATIO', 'Коэффициент шкалы: узкий / широкий экран', 'Заголовки', 1.05, 1.6, 0.005),
    ('NUM_MUL', 'Множитель крупных цифр', 'Крупные цифры', 0.6, 1.5, 0.01),
    ('SPACE_MUL', 'Множитель отступов', 'Отступы', 0.5, 1.6, 0.01),
    ('SPACE_MOBILE', 'На узком экране: N × … + … px', 'Отступы', 0, 16, 0.05),
    ('LEADING', 'Добавка: обычный и крупный текст, px', 'Высота строки', 0, 16, 0.5),
    ('LEADING_S', 'Добавка: мелкий текст, px', 'Высота строки', 0, 16, 0.5),
    ('LEADING_H', 'Добавка: заголовки и цифры, px', 'Высота строки', 0, 20, 0.5),
    ('LEADING_NARROW', 'Добавка: узкая колонка, px', 'Высота строки', 0, 12, 0.5),
    ('WRAP', 'Ширина контента, px', 'Ширины', 1000, 2000, 10),
    ('MEASURE', 'Длина строки текста, знаков', 'Ширины', 40, 100, 1),
]

STEPS = {'h4': 0, 'h3': 1, 'h2': 2, 'h1': 4}
# крупные цифры: px на узком и широком экране (до множителя NUM_MUL)
NUM = {'step': (40, 64), 'stat': (32, 48), 'price': (28, 40), 'gain': (26, 36),
       'csi': (24, 32), 'phone': (22, 28), 'sum': (20, 24)}
SPACES = [16, 18, 20, 24, 28, 32, 36, 40, 48, 56, 64, 72, 80, 96, 120, 128]


def settings():
    """Текущие настройки из блока выше (имя → значение)."""
    return {f[0]: globals()[f[0]] for f in FIELDS}


def rem(px):
    return ('%.4f' % (px / 16)).rstrip('0').rstrip('.') + 'rem'


def fluid(lo, hi, w):
    """Плавно от lo (на экране w[0]) до hi (на экране w[1]), за пределами — не меняется."""
    if abs(hi - lo) < 1e-6 or w[1] <= w[0]:
        return rem(hi)
    slope = (hi - lo) / (w[1] - w[0])
    return 'clamp(%s,%.4fvw + %s,%s)' % (rem(min(lo, hi)), slope * 100, rem(lo - slope * w[0]), rem(max(lo, hi)))


def css(s=None):
    s = s or settings()
    L = ['/* Создано сборкой из shared/scale.py — не править руками: настройки меняются там (или в панели настроек на локальном сервере). */',
         'html{font-size:%g%%}' % s['ROOT'], ':root{']
    L.append('  --fs-s:%s; --fs-m:%s; --fs-l:%s; /* крупный %g → %gpx */'
             % (rem(s['TEXT_S']), rem(s['TEXT_M']), fluid(*s['TEXT_L'], s['SCREEN_SPACE']), *s['TEXT_L']))
    L.append('  --leading:%s; --leading-s:%s; --leading-h:%s; --leading-narrow:%s;'
             % tuple(rem(s[k]) for k in ('LEADING', 'LEADING_S', 'LEADING_H', 'LEADING_NARROW')))
    for name in ('h1', 'h2', 'h3', 'h4'):
        k = STEPS[name]
        lo, hi = s['HEAD_BASE'][0] * s['HEAD_RATIO'][0] ** k, s['HEAD_BASE'][1] * s['HEAD_RATIO'][1] ** k
        L.append('  --%s-fluid:%s; /* %.0f → %.0fpx */' % (name, fluid(lo, hi, s['SCREEN']), lo, hi))
    for name, (lo, hi) in NUM.items():
        lo, hi = lo * s['NUM_MUL'], hi * s['NUM_MUL']
        L.append('  --num-%s:%s; /* %.0f → %.0fpx */' % (name, fluid(lo, hi, s['SCREEN']), lo, hi))
    # множитель отступов отдельно: им умножаются отступы, которые считаются не от экрана, а от ширины блока (поля карточек)
    L.append('  --space-mul:%g;' % s['SPACE_MUL'])
    k, add = s['SPACE_MOBILE']
    for n in SPACES:
        lo, hi = (n * k + add) * s['SPACE_MUL'], n * s['SPACE_MUL']
        L.append('  --sp-%d:%s;' % (n, fluid(lo, hi, s['SCREEN_SPACE'])))
    L.append('  --wrap:%s; --measure:%gch;' % (rem(s['WRAP']), s['MEASURE']))
    L.append('}')
    return '\n'.join(L) + '\n'


def write(styles_dir):
    path = os.path.join(styles_dir, '00-tokens.css')
    new = css()
    old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != new:
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(new)


def save(values):
    """Переписать блок НАСТРОЙКИ в этом файле новыми значениями (комментарии строк сохраняются)."""
    path = os.path.abspath(__file__)
    src = open(path, encoding='utf-8').read()
    for name, *_ in FIELDS:
        if name not in values:
            continue
        v = values[name]
        val = '[%s]' % ', '.join('%g' % x for x in v) if isinstance(v, (list, tuple)) else '%g' % v
        src, n = re.subn(r'(?m)^%s = [^#\n]*(  #)' % name, lambda m: '%s = %s%s' % (name, val, m.group(1)), src, count=1)
        if not n:
            raise ValueError('нет настройки ' + name)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(src)
