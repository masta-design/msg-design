# -*- coding: utf-8 -*-
"""Библиотека компонентов — страница для команды и программистов: мелкие элементы, из которых собраны секции.
Только то, что уже есть в shared (blocks.py, common.py, styles/, app.js); новых компонентов здесь не придумываем.

Группы — GROUPS ниже: (название, якорь, [ряды]). Ряд — R(название, описание, демо, якорь, cls=, states=, js=, code=):
- описание — зачем компонент и где стоит на сайте, без функций генератора (программисту они не нужны);
- cls — классы и атрибуты разметки, states — состояния, js — что делает app.js;
- под демо раскрывается «HTML»: разметка демо, собранная автоматически (служебные обёртки .cmp* убраны,
  иконки — в виде вёрстки: SVG-спрайт icons.svg); code= — свой текст вместо неё (токены — CSS-переменные), code=False — без кода.
Функция генератора, которой компонент собран, указана в комментарии у ряда (# gen: ...)."""
import html as _html
import os
import re
from html.parser import HTMLParser

import blocks as B
from blocks import I, L, M, ann, btn, head, hero, ph, sec
from common import crumbs, search_box, BRAND_MAX
from lib_settings import F, FL, FT

TEL = '+7 000 000-00-00'  # демо обезличено, как в библиотеке секций
STYLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shared', 'styles')


def code(*names):
    return ', '.join('<code>%s</code>' % n for n in names)


# ------------------------------------------------------------------ HTML демо → текст для программиста
VOID = {'input', 'br', 'img', 'hr', 'meta', 'source', 'col', 'wbr'}
INLINE = {'a', 'b', 'strong', 'i', 'em', 'small', 'code', 'span', 'svg', 'use', 'sup', 'sub', 'br'}


class _Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = ['#root', [], []]
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        n = [tag, attrs, []]
        self.stack[-1][2].append(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1][2].append([tag, attrs, []])

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1][2].append(data)


def _cls(n):
    return (dict(n[1]).get('class') or '').split()


def _text(n):
    return n if isinstance(n, str) else ''.join(_text(c) for c in n[2])


def _clean(nodes):
    """Убирает служебные обёртки страницы (.cmp*), подписи вариантов делает комментариями, иконки — как в вёрстке (SVG-спрайт)."""
    out = []
    for n in nodes:
        if isinstance(n, str):
            out.append(n)
            continue
        c = _cls(n)
        if 'cmp-l' in c:
            out.append(['#c', ' '.join(_text(n).split()), []])
            continue
        own = [x for x in c if not (x == 'cmp' or x.startswith('cmp-'))]
        if c and not own and n[0] in ('div', 'span', 'section'):  # обёртка только этой страницы
            out += _clean(n[2])
            continue
        if len(own) < len(c):  # компонент со служебным классом страницы: служебный убираем
            n = [n[0], [(k, ' '.join(own) if k == 'class' else v) for k, v in n[1]], n[2]]
        if n[0] == 'i' and 'ms' in c:
            a = dict(n[1])
            out.append(['svg', [('class', ' '.join(c)), ('aria-hidden', 'true')], [['use', [('href', '../shared/icons.svg#' + a.get('data-i', ''))], []]]])
            continue
        out.append([n[0], n[1], _clean(n[2])])
    return _fold(out)


def _fold(nodes):
    """Длинный ряд одинаковых элементов (варианты списка, слайды, города) — первые три и комментарий «ещё N»."""
    els = [n for n in nodes if not (isinstance(n, str) and not n.strip())]
    kf = lambda n: (n[0], dict(n[1]).get('class')) if isinstance(n, list) and n[0] != '#c' else None
    out, i = [], 0
    while i < len(els):
        n, j = els[i], i
        key = kf(n)
        while key and j + 1 < len(els) and kf(els[j + 1]) == key:
            j += 1
        run = j - i + 1
        if key and run > 4:
            out += els[i:i + 3] + [['#c', '… ещё %d таких же' % (run - 3), []]]
        else:
            out += els[i:j + 1]
        i = j + 1
    return out


def _attrs(a):
    return ''.join(' %s' % k if v is None else ' %s="%s"' % (k, _html.escape(v, quote=True)) for k, v in a)


def _inline(n):
    if isinstance(n, str):
        return _html.escape(re.sub(r'\s+', ' ', n), quote=False)
    if n[0] == '#c':
        return '<!-- %s -->' % n[1]
    if n[0] in VOID:
        return '<%s%s>' % (n[0], _attrs(n[1]))
    return '<%s%s>%s</%s>' % (n[0], _attrs(n[1]), ''.join(_inline(c) for c in n[2]).strip(), n[0])


def _pretty(n, depth=0):
    pad = '  ' * depth
    if isinstance(n, str):
        t = ' '.join(n.split())
        return [pad + _html.escape(t, quote=False)] if t else []
    one = _inline(n)
    # в одну строку: короткий элемент или текст со строчными тегами внутри (абзац со ссылкой)
    if n[0] == '#c' or n[0] in VOID or len(one) + len(pad) <= 100 or not any(isinstance(c, list) and c[0] not in INLINE for c in n[2]):
        return [pad + one]
    lines = [pad + '<%s%s>' % (n[0], _attrs(n[1]))]
    for c in n[2]:
        lines += _pretty(c, depth + 1)
    return lines + [pad + '</%s>' % n[0]]


def html_code(demo):
    t = _Tree()
    t.feed(demo)
    lines = []
    for n in _clean(t.root[2]):
        lines += _pretty(n)
    return '\n'.join(lines)


def css_vars(*names):
    """Значения CSS-переменных из shared/styles (00-tokens.css, 01-base.css) — для рядов с токенами."""
    src = ''.join(open(os.path.join(STYLES, f), encoding='utf-8').read() for f in ('00-tokens.css', '01-base.css'))
    src = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
    found = dict(re.findall(r'(--[\w-]+)\s*:\s*([^;]+);', src))
    return '\n'.join('%s: %s;' % (n, found[n].strip()) for n in names if n in found)


# ------------------------------------------------------------------ ряды
def R(name, about, demo, rid, cls=None, states=None, js=None, code=None):
    """Ряд: слева название, описание и справка для разработчика, справа компонент в рабочем виде, под ним — его HTML."""
    spec = ''.join('<dt>%s</dt><dd>%s</dd>' % (k, v) for k, v in (('Классы', cls), ('Состояния', states), ('Поведение', js)) if v)
    if code is None:
        code_txt, label = html_code(demo), 'HTML'
    elif code is False:
        code_txt, label = '', ''
    else:
        code_txt, label = code, 'CSS'
    src = ('<details class="cmp-code"><summary>%s</summary><pre><code>%s</code></pre></details>' % (label, code_txt if label == 'CSS' else _html.escape(code_txt, quote=False))
           if code_txt else '')
    return (rid, name, '<div class="cmp" id="%s"><div class="cmp-h"><h3 class="h4">%s</h3><p class="caption">%s</p>%s</div><div class="cmp-demo">%s%s</div></div>'
            % (rid, name, about, '<dl class="cmp-dl">%s</dl>' % spec if spec else '', demo, src))


def V(label, html):
    """Вариант внутри ряда: подпись сверху, под ней компонент. В HTML ряда подпись становится комментарием."""
    return '<div class="cmp-v"><p class="cmp-l">%s</p>%s</div>' % (label, html)


def row(*items):
    return '<div class="cmp-row">%s</div>' % ''.join(items)


# ------------------------------------------------------------------ 1. Основы
def g_base():
    sw = lambda var, note='': '<div class="cmp-sw"><span style="background:var(%s)"></span><code>%s</code>%s</div>' % (
        var, var, '<small class="caption">%s</small>' % note if note else '')
    sw_text = lambda var, note: '<div class="cmp-sw"><span class="cmp-sw-t" style="color:var(%s)">Аа</span><code>%s</code><small class="caption">%s</small></div>' % (var, var, note)
    sw_inv = lambda var, note: '<div class="cmp-sw"><span class="cmp-sw-t cmp-dark" style="color:var(%s)">Аа</span><code>%s</code><small class="caption">%s</small></div>' % (var, var, note)
    text_vars = ['--text-primary', '--text-secondary', '--text-link', '--text-link-hover', '--text-inverse-primary', '--text-inverse-secondary', '--text-inverse-link',
                 '--text-error', '--text-success']
    base_vars = ['--ink', '--ink-2', '--accent', '--accent-hover', '--accent-soft', '--bg', '--bg-alt', '--line', '--border-strong', '--ph', '--ph-line']
    colors = ('<div class="cmp-sws">%s</div>' % ''.join([
        sw_text('--text-primary', 'основной текст, #111'), sw_text('--text-secondary', 'второстепенный, #555'), sw_text('--text-link', 'ссылки, #2457F5'),
        sw_inv('--text-inverse-primary', 'на тёмном фоне'), sw_inv('--text-inverse-secondary', 'на тёмном, второстепенный'), sw_inv('--text-inverse-link', 'ссылка на тёмном'),
        sw_text('--text-error', 'ошибка поля'), sw_text('--text-success', 'успех')]) +
        '<div class="cmp-sws">%s</div>' % ''.join([
            sw('--accent', 'кнопки, ссылки, активное'), sw('--accent-hover', 'наведение'), sw('--accent-soft', 'подложка наведения'),
            sw('--bg', 'фон, белый'), sw('--bg-alt', 'серый фон секции и подложки'), sw('--line', 'линии и рамки'),
            sw('--border-strong', 'рамка заметная'), sw('--ph', 'заглушка изображения')]))
    sizes = ''.join('<div class="cmp-type"><code>%s</code><p style="font-size:var(%s);line-height:var(%s)">%s</p></div>' % (v, v, lh, t) for v, lh, t in [
        ('--fs-s', '--lh-s', '14px — подписи, сноски, мелкий текст'), ('--fs-m', '--lh', '16px — основной текст'),
        ('--fs-l', '--lh-l', '18px, на телефоне 16px — лид, подзаголовки, списки')])
    sizes += ''.join('<div class="cmp-type"><code>%s</code><p style="font-weight:var(%s)">%s</p></div>' % (v, v, t) for v, t in [
        ('--fw-regular', '400 — обычный текст'), ('--fw-medium', '500 — пункты меню, чипы'), ('--fw-bold', '700 — заголовки, кнопки, цена')])
    heads = ''.join('<div class="cmp-type"><code>%s, %s</code><%s>Заголовок %s</%s></div>' % (t, v, t, t, t) for t, v in [
        ('h1', '--h1-fluid 32→61'), ('h2', '--h2-fluid 24→35'), ('h3', '--h3-fluid 21→26'), ('h4', '--h4-fluid 18→20')])
    num_list = [('--num-step', '01', 'номер шага, 40→64'), ('--num-stat', '500 000+', 'цифры компании, 32→48'), ('--num-price', '0 000 ₽', 'цена в hero, телефон колл-центра, 28→40'),
                ('--num-gain', '0 000 ₽', 'выгода, 26→36'), ('--num-csi', '4,9', 'оценка, 24→32'), ('--num-phone', TEL, 'телефон в карточках, цена тарифа, 22→28'),
                ('--num-sum', '0 000 ₽', 'суммы в расчётах, 20→24')]
    nums = ''.join('<div class="cmp-type"><code>%s</code><span class="cmp-num" style="font-size:var(%s)">%s</span><small class="caption">%s</small></div>' % (v, v, n, d)
                   for v, n, d in num_list)
    classes = ''.join('<div class="cmp-type"><code>%s</code>%s</div>' % (c, h) for c, h in [
        ('.kicker', '<p class="kicker">Надзаголовок</p>'), ('.lead', '<p class="lead">%s</p>' % FL), ('.muted', '<p class="muted">%s</p>' % FT),
        ('.caption', '<p class="caption">Подпись под элементом</p>'), ('.small', '<p class="small">Мелкий текст основного цвета</p>'),
        ('.note-foot', '<p class="note-foot" style="margin-top:0">* Сноска под секцией.</p>')])
    sp_n = (16, 18, 20, 24, 28, 32, 36, 40, 48, 56, 64, 72, 80, 96, 120, 128)
    sp = ''.join('<div class="cmp-sp"><code>--sp-%d</code><span style="width:var(--sp-%d)"></span><small class="caption">%d px, на 768px и уже — %d px</small></div>'
                 % (n, n, n, n // 2 + 4) for n in sp_n)
    sp += ''.join('<div class="cmp-sp"><code>%s</code><span style="width:var(%s)"></span><small class="caption">%s</small></div>' % (v, v, d) for v, d in [
        ('--sec-py', 'отступ секции сверху и снизу, = --sp-96'), ('--same-gap', 'между секциями с одним фоном, = --sp-128'), ('--hero-gap', 'от hero до белой секции, = --sp-96')])
    return [
        R('Цвета', 'Текст — 3 цвета и те же 3 на тёмном фоне, плюс цвета валидации. Ниже — акцент, фоны, линии. Синий только у кнопок, ссылок и активных состояний',
          colors, 'c-colors', cls='Только переменные, цвета числом в стилях не писать', code=css_vars(*(text_vars + base_vars))),
        R('Текст: размер и толщина', '3 размера и 3 толщины на весь сайт, новых не добавлять. На телефоне текст не крупнее 16px. Высота строки — «размер + добавка», плотность всей типографики меняется добавками',
          sizes, 'c-sizes', cls=code('--fs-s', '--fs-m', '--fs-l', '--lh-s', '--lh', '--lh-l', '--fw-*'),
          code=css_vars('--fs-s', '--fs-m', '--fs-l', '--leading', '--leading-s', '--leading-h', '--leading-narrow', '--lh', '--lh-s', '--lh-h', '--lh-l',
                        '--fw-regular', '--fw-medium', '--fw-bold')),
        R('Заголовки', 'Размер плавно меняется от 360 до 1680px, без ступенек. В колонках сеток (карточки, шаги) — от ширины колонки, но не крупнее обычного',
          heads, 'c-heads', cls=code('h1–h4', '.h1–.h4') + ' (вид заголовка без смены уровня); в колонках ' + code('--h3-col', '--h4-col'),
          code=css_vars('--h1-fluid', '--h2-fluid', '--h3-fluid', '--h4-fluid', '--h3-col', '--h4-col')),
        R('Крупные цифры', 'Цены, телефоны, номера шагов, цифры компании. Размер только из этих переменных, высота строки ' + code('--lh-h'),
          nums, 'c-nums', code=css_vars(*[v for v, _, _ in num_list])),
        R('Классы текста', 'Надзаголовок, лид, второстепенный текст, подпись, мелкий текст, сноска под секцией', classes, 'c-text',
          cls=code('.kicker', '.lead', '.muted', '.caption', '.small', '.note-foot'), code=False),
        R('Шапка секции', 'Надзаголовок, заголовок и подзаголовок секции; справа может стоять ссылка или кнопка. На телефоне правая часть уходит под заголовок',
          head(F, FL, kicker='Надзаголовок', right='<a class="link-more" href="#">Ссылка справа %s</a>' % I('chevron_right')), 'c-head',  # gen: head()
          cls=code('.sec-head')),
        R('Отступы', 'Гибкие: N px на экране от 1680px, N/2 + 4 px на 768px и уже, между ними плавно. Отступы меньше 16px, внутри кнопок и полей — фиксированные; внутри текста — в долях строки (' + code('.5lh') + ')',
          sp, 'c-space', cls=code('--sp-N', '--sec-py', '--same-gap', '--hero-gap'),
          code=css_vars(*(['--sp-%d' % n for n in sp_n] + ['--sec-py', '--same-gap', '--hero-gap']))),
    ]


# ------------------------------------------------------------------ 2. Кнопки и ссылки
def g_buttons():
    return [
        # gen: btn(text, href, kind, attrs, sm)
        R('Кнопка', 'Главная и второстепенная, обычная и маленькая. На всю ширину — кнопка отправки формы; в мобильной версии кнопки секций растягиваются сами. Две кнопки рядом — в группе с промежутком 12px',
          row(V('primary', btn('Главное действие')), V('secondary', btn('Второе действие', '#', 'secondary')),
              V('primary, маленькая', btn('Маленькая', sm=True)), V('secondary, маленькая', btn('Маленькая', '#', 'secondary', sm=True))) +
          row(V('на всю ширину', '<div class="cmp-narrow"><button class="btn btn-primary btn-block" type="button">Отправить заявку</button></div>'),
              V('группа', '<div class="btns">%s%s</div>' % (btn('Главное действие'), btn('Второе действие', '#', 'secondary')))), 'c-btn',
          cls=code('.btn', '.btn-primary', '.btn-secondary', '.btn-sm', '.btn-block', '.btns'),
          states='наведение (темнее), фокус с клавиатуры (обводка). Неактивной кнопки на сайте нет',
          js='кнопка с ' + code('data-modal') + ' открывает окно заявки (см. «Модальное окно»)'),
        # gen: <a>, .link-more + I('chevron_right'), title_link(title, href)
        R('Ссылки', 'Ссылка в тексте; тихая — цветом текста, синяя только при наведении (перечень сервисов в карточках «Стать партнёром по продажам»); ссылка с шевроном («Все новости», «Ссылка на раздел»), бывает и кнопкой; заголовок-ссылка — заголовок группы со стрелкой (каталог сервисов). В таблице ссылка цветом текста с подчёркиванием',
          row(V('в тексте', '<p>Обычный текст и <a href="#">ссылка в тексте</a>, затем снова текст.</p>'),
              V('с шевроном', '<a class="link-more" href="#">Ссылка на раздел %s</a>' % I('chevron_right')),
              V('тихая', '<p class="muted"><a class="link-quiet" href="#">Первая ссылка</a>, <a class="link-quiet" href="#">вторая ссылка</a></p>'),
              V('кнопка-ссылка', '<button type="button" class="link-more">Показать все города (24)</button>')) +
          V('заголовок-ссылка', '<h2>%s</h2>' % B.title_link('Заголовок-ссылка', '#')), 'c-link',
          cls=code('a', 'a.link-quiet', '.link-more', 'button.link-more', 'h2 > a .arrow', '.dtable a'), states='наведение: темнее и с подчёркиванием; тихая — синяя и с подчёркиванием'),
        # gen: copy_btn(text, attr, short)
        R('Кнопка «Скопировать»', 'Копирует почту или реквизиты («Контакты», таблица реквизитов). Иконка и подпись; узкий вариант — только иконка',
          B.copy_btn('Скопировать', 'data-copy="Текст для копирования"'), 'c-copy',
          cls=code('.ct-copy', '.ct-copy-short', 'data-copy'), states='после нажатия подпись «Скопировано» на 2 секунды',
          js='копирует текст из ' + code('data-copy="…"') + '; пустой ' + code('data-copy') + ' — строки таблицы рядом с кнопкой («Название: значение»): '
             + code('.dt-line') + ' секции или ' + code('.ct-req') + ' блока реквизитов. Тот же обработчик у кнопки под «Таблицей условий»'),
    ]


# ------------------------------------------------------------------ 3. Формы
def g_forms():
    f = B.field
    fields = ('<div class="cmp-form">%s</div>' % ''.join([
        V('текст, обязательное', f('Имя', 'n1', True)), V('телефон', f('Телефон', 'n2', True, 'tel', '+7 ___ ___-__-__')),
        V('число', f('Площадь, м²', 'n3', kind='number', hint='Например, 54')), V('дата', f('Дата передачи ключей', 'n4', kind='date')),
        V('список', f('Тема', 'n6', kind=['Первый вариант', 'Второй вариант', 'Третий вариант'])),
        V('с подсказкой под полем', f('Номер сертификата', 'n8', hint='Например, ДС-000123', tip='Номер указан в письме, которое пришло после покупки')),
        V('ошибка: пустое обязательное', f('Имя', 'n9', True, cls='err')), V('ошибка в списке', f('Сервис', 'n10', True, 'service', cls='err'))]) +
        '<div class="cmp-form cmp-form-1">%s</div>' % V('многострочное', f('Комментарий', 'n5', kind='area', hint='Опишите ситуацию или вопрос')))
    form = '<div class="card form-card form-wrap cmp-narrow">%s</div>' % B.form_fields('Название сервиса', kind='ask')
    return [
        # gen: field(label, name, req, kind, hint, cls, tip); kind: тип input, 'area', 'service' или список вариантов
        R('Поле ввода', 'Одно поле на все случаи: строка, телефон, число, дата, выпадающий список, многострочное. Подпись над полем, звёздочка — обязательное. '
          'Подсказка внутри поля — пример заполнения, строка под полем — пояснение. Ошибка — красная рамка и под полем текст «Заполните поле». '
          'Подпись связана с полем: ' + code('label for') + ' = ' + code('id') + ' поля, строка под полем — ' + code('aria-describedby'),
          fields, 'c-field',
          cls=code('.field', '.field label', 'label i', 'input', 'select', 'textarea', '.form-hint', '.field.err', '.err-msg'),
          states='обычное, фокус (синяя рамка), ошибка ' + code('.err') + ' + ' + code('aria-invalid="true"') + ' + ' + code('.err-msg')
                 + ', выключено ' + code('disabled') + '',
          js='при отправке пустым обязательным полям ставит ' + code('.err') + ', ' + code('aria-invalid') + ' и текст ' + code('.err-msg')
             + ' (связан через ' + code('aria-describedby') + '), фокус — на первое; ошибка снимается, как только поле заполнено'),
        # gen: agree()
        R('Галочка согласия', 'Единственный чекбокс на сайте: согласие на обработку персональных данных, без звёздочки. Обе ссылки открываются в новой вкладке, чтобы не потерять заполненную форму',
          '<div class="cmp-narrow">%s</div>' % B.agree(), 'c-agree', cls=code('.agree'), states='не отмечена — форма не отправляется, фокус переходит на галочку'),
        # gen: seg(label, name, options, cls)
        R('Переключатель', 'Выбор одного из 2–3 вариантов: способ ответа, «Продавать или выполнять услуги». Это радиокнопки в виде сегментов',
          '<div class="cmp-form">%s%s</div>' % (B.seg('Три варианта', 'sg1', [('a', 'Первый'), ('b', 'Второй'), ('c', 'Третий')]),
                                               B.seg('Два варианта', 'sg2', [('a', 'Первый'), ('b', 'Второй')], 'seg-2')), 'c-seg',
          cls=code('.seg', '.seg-2', 'input[type=radio]'), states='выбран первый вариант',
          js='в форме вопроса показывает поле для выбранного способа ответа (' + code('data-reply') + ')'),
        # gen: form_fields(kind='ask'), svc_line(service)
        R('Форма заявки', 'Форма целиком: поля, галочка согласия, кнопка; после отправки — экран «Вопрос отправлен». '
          'Все виды форм собраны из тех же полей',
          form, 'c-form', cls=code('.form-wrap', 'form.form', 'input[type=hidden] name=service, promo', '.success', '.is-done'),
          states='заполнение, ошибки, отправлено (' + code('.form-wrap.is-done') + ' показывает ' + code('.success') + ')',
          js='окно заявки пишет сервис, тариф и акцию в скрытые поля; проверка обязательных полей, экран успеха, «Отправить ещё одну» возвращает форму. Отправки на сервер в дизайне нет'),
        # gen: search_box() в common.py
        R('Поиск', 'Поле поиска с выпадающим окном: популярные запросы и сервисы. Стоит в окне поиска шапки и на странице 404',
          '<div class="cmp-search">%s</div>' % search_box(), 'c-search', cls=code('.search', '.search-drop', '.search-chips', '.search-res'),
          states='окно видно, пока поле в фокусе'),
    ]


# ------------------------------------------------------------------ 4. Иконки
def g_icons():
    used = [('chevron_right', 'ссылки, «Дальше»'), ('chevron_left', 'назад, слайдер'), ('expand_more', 'раскрыть'), ('expand_less', 'закрыть'),
            ('arrow_outward', 'карточка-ссылка'), ('arrow_back', 'пагинация'), ('arrow_forward', 'пагинация'), ('download', 'скачать'),
            ('content_copy', 'скопировать'), ('search', 'поиск'), ('info', 'примечание'), ('warning', 'предупреждение')]
    used_b = [('check', 'галочка «входит», успех'), ('add', 'аккордеон'), ('remove', 'аккордеон'), ('close', 'закрыть окно')]
    cell = lambda n, d, m='': '<div class="cmp-ic">%s<code>%s</code><small class="caption">%s</small></div>' % (I(n, m), n, d)
    files = ''.join(cell(i, t) for t, i in B.FILE_ICONS.items() if t != 'DOC') + cell('draft', 'другой тип')
    return [
        # gen: I('имя', mod)
        R('Иконка', 'Google Material Symbols, стиль Sharp. Размер 1.2em от текста рядом, цвет — цвет этого текста. К жирному тексту — толще, звёзды и play — залитые',
          row(V('тонкая, по умолчанию', '<span class="cmp-big">%s %s %s</span>' % (I('home'), I('star'), I('check'))),
              V('толще — к жирному тексту', '<span class="cmp-big">%s %s %s</span>' % (I('home', 'b'), I('star', 'b'), I('check', 'b'))),
              V('залитая — звёзды, play', '<span class="cmp-big">%s %s</span>' % (I('star', 'fill'), I('play_arrow', 'fill')))) +
          row(V('у текста 14px', '<p class="small">%s Мелкий текст</p>' % I('info')), V('16px', '<p>%s Основной текст</p>' % I('info')),
              V('18px', '<p class="lead">%s Крупный текст</p>' % I('info')), V('в ссылке', '<a href="#">%s Ссылка с иконкой</a>' % I('download'))), 'c-icon',
          cls=code('.ms', '.ms-b', '.ms-fill'),
          states='в дизайне иконка — шрифт Material Symbols (' + code('&lt;i class="ms" data-i="имя"&gt;') + '); в вёрстке — SVG-спрайт ' + code('shared/icons.svg')
          + ' только с нужными иконками, как в HTML ниже'),
        R('Иконки сайта', 'Все иконки, которые есть в дизайне. Новую иконку добавлять сюда и в спрайт вёрстки',
          '<div class="cmp-ics-g">%s%s%s</div>' % (V('тонкие', '<div class="cmp-ics">%s</div>' % ''.join(cell(n, d) for n, d in used)),
                                                  V('толще — к жирному тексту и элементам управления', '<div class="cmp-ics">%s</div>' % ''.join(cell(n, d, 'b') for n, d in used_b)),
                                                  V('типы файлов в «Документах»: PDF, DOCX и DOC, XLSX, PPTX, ZIP, остальные', '<div class="cmp-ics">%s</div>' % files)),
          'c-icons-used', code=False),
        # gen: BRAND_MAX в common.py
        R('Логотип мессенджера', 'MAX — одноцветный SVG цвета ссылки, единственное исключение из Material Symbols',
          '<div class="btns"><a class="ct-pill" href="#">%sMAX</a></div>' % BRAND_MAX, 'c-brand',
          cls=code('.ct-pill', '.brand')),
    ]


# ------------------------------------------------------------------ 5. Навигация
def g_nav():
    cr = crumbs([('Главная', '#'), ('Раздел', '#'), ('Подраздел', '#'), ('Текущая страница', None)]).replace('class="wrap crumbs"', 'class="crumbs"')
    sn = B.subnav([('cmp-x1', 'Первый раздел'), ('cmp-x2', 'Второй раздел'), ('cmp-x3', 'Третий раздел'), ('cmp-x4', 'Четвёртый раздел')]).replace('class="sn"', 'class="sn is-active"', 1)
    chips = ''.join('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d">%s <span class="count">%d</span></button>'
                    % (' is-active' if i == 0 else '', 'true' if i == 0 else 'false', i, t, c) for i, (t, c) in enumerate([('Первая вкладка', 24), ('Вторая', 60), ('Третья', 8)]))
    panels = ''.join('<div role="tabpanel" data-panel="%d"%s><p class="muted">Содержимое вкладки %d.</p></div>' % (i, '' if i == 0 else ' hidden', i + 1) for i in range(3))
    tabs = '<div data-tabs><div class="tab-chips" role="tablist">%s</div>%s</div>' % (chips, panels)
    slides = ''.join('<div>%s</div>' % ph('слайд %d, 3:2' % i, '3x2') for i in range(1, 7))
    slider = '<div class="slider"><div class="slider-track">%s</div>%s</div>' % (slides, B.slider_nav())
    return [
        # gen: crumbs(items) в common.py, на страницах C(...)
        R('Хлебные крошки', 'Путь до страницы, без самой страницы: список ' + code('ol') + ', разделитель «/» рисует CSS (диктор его не читает). '
          'На телефоне — только предыдущий раздел со стрелкой назад', cr, 'c-crumbs', cls=code('nav.crumbs', '.crumbs ol', '.crumbs li')),
        # gen: subnav(items)
        R('Подменю', 'Разделы длинной страницы. На страницах прилипает под шапкой; на узком экране — лента с прокруткой, для мыши со стрелками по краям', '<div class="cmp-subnav">%s</div>' % sn, 'c-subnav',
          cls=code('.subnav', 'a.sn', '.sn-arr'), states='активный пункт ' + code('.is-active'),
          js='подсвечивает раздел, который сейчас на экране, и прокручивает ленту к нему; плавный переход по якорю с учётом шапки'),
        R('Вкладки', 'Переключение содержимого без перехода: вкладки на странице «Акции», вкладки «Списка городов», «Таблица тарифов» на телефоне. Число справа — сколько элементов внутри',
          tabs, 'c-tabs', cls=code('[data-tabs]', '.tab-chips', '.chip', '.count', 'data-tab', 'data-panel'), states='выбранная ' + code('.is-active', 'aria-selected="true"'),
          js='показывает панель с тем же номером ' + code('data-panel') + ', остальные прячет (' + code('hidden') + ')'),
        # gen: pager(cur, total)
        R('Пагинация', 'По гайду Контура: номера, многоточия, «Дальше» (на последней странице серая). Под выбранной — подсказка Ctrl + ← / →',
          row(V('3 страницы, первая', B.pager(1, 3)), V('12 страниц, пятая', B.pager(5, 12)), V('12 страниц, последняя', B.pager(12, 12))), 'c-pager',
          cls=code('.pager', '.pg-num', '.pg-cur', '.pg-gap', '.pg-next', '.is-off'), states='выбранная страница ' + code('aria-current="page"'),
          js='Ctrl + ← / → листает. В дизайне номера перерисовываются без загрузки страницы по готовым раскладкам из ' + code('data-items')
             + ' (их считает сборка); на сайте номера рисует сервер, ' + code('data-items') + ' не нужен'),
        R('Слайдер', 'Ряд карточек со стрелками: отзывы, галерея, логотипы партнёров. Точки слева, стрелки справа; на сенсорном экране — лента с прокруткой пальцем',
          slider, 'c-slider', cls=code('.slider', '.slider-track', '.slider-nav', '.dot', '.slider-btn'), states='точка текущей страницы ' + code('.is-active') + '; стрелка у края неактивна',
          js='строит точки по числу страниц, листает по стрелкам и точкам'),
    ]


# ------------------------------------------------------------------ 6. Карточки
def g_cards():
    sv = lambda **c: B.img_card(dict(img='фото карточки, 3:2', title='Заголовок карточки', **c))
    ics = [dict(ico=I('home_repair_service'), title='С описанием', text=FT), dict(ico=I('fact_check'), title='Со списком', list=['Пункт списка', 'Пункт списка', 'Пункт списка']),
           dict(ico=I('key'), title='Карточка-ссылка', text=FT, href='#')]
    files = [('Название документа в одну-две строки', 'PDF, 320 КБ, от 01.09.2026'), ('Таблица', 'XLSX, 48 КБ, от 01.09.2026'), ('Архив', 'ZIP, 2,1 МБ, от 01.09.2026')]
    return [
        R('Карточка', 'Белая с рамкой: форма заявки, «Две карточки»', '<div class="card cmp-narrow"><h4>Заголовок карточки</h4><p class="muted">%s</p></div>' % FT, 'c-card',
          cls=code('.card')),
        # gen: img_card(c)
        R('Карточка с фото', 'Сервисы, акции, новости. Всегда вертикальная, фото 3:2. Плашка на фото — только дата; цена с периодом через слэш; описание, ссылки-капсулы или кнопка. Без ссылок-капсул карточка целиком — ссылка',
          '<div class="grid g3">%s%s%s</div>' % (sv(date='1 декабря 2026', desc=FT, href='#'), sv(price='0 000 ₽ / на 1 год', desc=FT, button=btn('Действие', sm=True)),
                                                sv(desc=FT, href='#', links=[('Первая ссылка', '#'), ('Вторая', '#', '0 000 ₽')])), 'c-svc',
          cls=code('.svc', '.svc-media', '.svc-tag', '.svc-body', '.price', '.svc-links', '.svc-foot'), states='наведение у карточки-ссылки'),
        # gen: icon_card(it, go=True)
        R('Карточка со значком', 'Секция «Карточки с иконкой»: значок, заголовок, текст или список. Карточка-ссылка — со стрелкой в углу',
          '<div class="grid g3 ic-grid">%s</div>' % ''.join(B.icon_card(it, go=True) for it in ics), 'c-inc', cls=code('.card.inc', '.ico', '.ic-go'),
          states='наведение у карточки-ссылки'),
        # gen: documents(items) и documents(items, id='bare')
        R('Карточка документа', 'Значок типа файла, название, размер и дата, значок скачивания; карточка целиком — ссылка. В секции «Документы» — до трёх в ряд, в тексте статьи — столбиком',
          V('в секции', '<div class="grid g3">%s</div>' % re.sub(r'^<div class="files">|</div>$', '', B.documents(files, id='bare'))) +
          V('в тексте статьи', '<div class="rich cmp-rich">%s</div>' % B.documents(files[:2], id='bare')), 'c-file',
          cls=code('.file', '.file-type', '.file-title', '.file-meta', '.file-dl', '.files'), states='наведение'),
        # gen: steps_v(items)
        R('Шаги столбиком', 'Номер слева, справа название и описание: колонки «Как подключить и как пользоваться»',
          '<div class="cmp-narrow">%s</div>' % B.steps_v([('Шаг процесса', FT), ('Второй шаг', FT), 'Шаг без описания']), 'c-step-n',
          cls=code('.cert-steps', '.step-n')),
    ]


# ------------------------------------------------------------------ 7. Содержимое
def g_content():
    acc = B.accordion(['Подпись группы', ('Пункт аккордеона', FL), (I('info'), 'Пункт с резюме', 'Короткое резюме второй строкой', FL), 'Вторая группа', ('Пункт аккордеона', FL)], '', id='bare')
    ctl = ('<div class="acc-all"><button type="button" data-acc-all="open">Раскрыть все%s</button>'
           '<button type="button" data-acc-all="close">Закрыть все%s</button></div>' % (I('expand_more'), I('expand_less')))
    r = ['Позиция', 'Значение', 'Условие с <a href="#">ссылкой</a>']
    tbl = B.data_table(['Столбец 1', 'Столбец 2'], ['Группа строк', r, r, 'Группа строк', r], first='Позиция', id='bare', note='Сноска к таблице.', copy='Скопировать')
    return [
        # gen: accordion(items, title, ...); без секции — id='bare'
        R('Аккордеон', 'Вопросы и ответы, состав и условия сервиса. Пункты бывают с резюме второй строкой и с подписями групп. Над списком — «Раскрыть все» и «Закрыть все». '
          'Секция целиком — в Библиотеке секций; сам список ставится и в текст статьи',
          '<section class="cmp-sec"><div class="acc-box">%s%s</div></section>' % (ctl, acc), 'c-acc',
          cls=code('.acc-box', '.acc-all', '.acc', '.acc-grp-h', 'details.acc-card', '.acc-sum', '.acc-body'),
          states='при загрузке открыт первый пункт; «Раскрыть все» или «Закрыть все» неактивна, когда делать нечего',
          js='кнопки раскрывают и закрывают все пункты; после «Закрыть все» страница возвращается к началу секции'),
        # gen: note_block(text, variant, link)
        R('Примечание', 'Важная оговорка в тексте: обычное на подложке, предупреждение в рамке; в конце может быть ссылка',
          '<div class="cmp-col">%s%s%s</div>' % (B.note_block('Примечание к тексту.'), B.note_block('Предупреждение, которое важно не пропустить.', 'warn'),
                                                B.note_block('Примечание со ссылкой.', link=('#', 'Подробнее'))), 'c-note', cls=code('.note', '.note.warn')),
        # gen: data_table(cols, rows, first, note, copy); без секции — id='bare'
        R('Таблица', 'Лимиты, условия, реквизиты. Строки-полосы, подписи групп, ссылки в ячейках цветом текста, кнопка «Скопировать» для реквизитов, сноска. Ставится и в текст статьи',
          '<section class="cmp-sec">%s</section>' % tbl, 'c-dtable', cls=code('.dtable', '.dt-copy'), js='«Скопировать» копирует таблицу текстом'),
        # gen: check_list(items, cls)
        R('Списки «входит» и «не входит»', 'Галочки — что входит, прочерки — что не входит',
          row(V('входит', B.check_list(['Пункт списка', 'Второй пункт', 'Третий пункт'])), V('не входит', B.check_list(['Пункт списка', 'Второй пункт'], 'check dash'))), 'c-lists',
          cls=code('ul.check', 'ul.check.dash')),
        R('Цена', 'Цена с периодом через слэш, период мельче', '<span class="price">0 000 ₽ <small>/ на 1 год</small></span>', 'c-price', cls=code('.price', '.price small')),
        # gen: phone_box(number, caption)
        R('Телефон с подписью', 'Крупный номер-ссылка и подпись под ним: «Форма заявки» (слева от формы), страница 404', B.phone_box(TEL, 'Подпись к телефону'), 'c-phone',
          cls=code('.phone-box', '.phone-big')),
    ]


# ------------------------------------------------------------------ 8. Медиа и окно
def g_media():
    phs = row(*[V(r.replace('x', ':'), ph('заглушка %s' % r, r)) for r in ('16x9', '4x3', '3x2', '1x1', '3x4', '21x9')])
    video = '<div class="cmp-narrow">%s</div>' % B.hero_media('ролик об услуге', '16x9', 'click')
    mt = ('<div class="mtabs cmp-narrow" role="tablist" aria-label="Вид заявки"><button type="button" role="tab" class="is-active" aria-selected="true">Хочу подключить сервис</button>'
          '<button type="button" role="tab" aria-selected="false" tabindex="-1">Уже есть сертификат</button><button type="button" role="tab" aria-selected="false" tabindex="-1">Партнёрство</button></div>')
    return [
        # gen: ph('что изображено', ratio)
        R('Заглушка изображения', 'Серый фон на месте фото; что изображено — в ' + code('aria-label') + '. В вёрстке заменяется на ' + code('img') + ' с той же пропорцией',
          '<div class="cmp-phs">%s</div>' % phs, 'c-ph', cls=code('.ph', '.r-16x9', '.r-4x3', '.r-3x2', '.r-1x1', '.r-3x4', '.r-21x9')),
        # gen: hero_media(label, ratio, video='click')
        R('Видео', 'Видео в hero, в «Медиа и тексте» и в статье: кнопка-капсула с иконкой play и подписью «Смотреть видео». В hero бывает автовоспроизведение без звука, тогда кнопки нет',
          video, 'c-video', cls=code('.hero-video', 'button.ph-play', '.ph-play-t', 'data-video="click"', 'data-video="auto"'),
          states='воспроизведение ' + code('.is-playing') + ' (иконка pause, подпись «Пауза»)',
          js='кнопка — ' + code('button') + ' внутри блока ' + code('role="group"') + ' с описанием ролика; в дизайне нажатие только меняет кнопку'),
        # gen: modal_html(), M(tab, service, ...)
        R('Модальное окно', 'Одно окно заявки на весь сайт, три вкладки. Открывает любая кнопка с ' + code('data-modal') + '; заголовок окна — текст этой кнопки, а сервис, тариф, акция и нужные поля приходят из её атрибутов',
          row(V("открыть: заявка", btn('Оставить заявку', '#', 'primary', M('buy'))), V("заявка на сервис", btn('Оформить сервис', '#', 'secondary', M('buy', 'Название сервиса'))),
              V("есть сертификат", btn('Получить помощь', '#', 'secondary', M('cert'))), V("вопрос", btn('Задать вопрос', '#', 'secondary', M('ask'))),
              V("партнёрство", btn('Стать партнёром', '#', 'secondary', M('partner', who='sales')))) + V('вкладки окна', mt), 'c-modal',
          cls=code('#modal', '.modal', '.modal-box', '.mtabs', 'data-modal', 'data-modal-tab', 'data-modal-service', 'data-modal-tariff', 'data-modal-promo', 'data-modal-fields', 'data-modal-who'),
          states='открыто ' + code('.modal.is-open') + ' и ' + code('html.modal-lock') + '; вкладки ' + code('buy', 'cert', 'partner', 'ask') + ', выбранная ' + code('aria-selected="true"'),
          js='открывает окно на нужной вкладке, подставляет сервис и поля, ставит фокус в первое поле. Пока окно открыто, страница под ним ' + code('inert')
             + ', Tab ходит по кругу внутри окна, прокрутка страницы заблокирована без сдвига; вкладки переключаются стрелками. '
             'Закрывается крестиком, по фону и Esc, фокус возвращается на кнопку, которая открыла окно'),
        # gen: cookie_bar(); на страницы ставит build.py
        R('Предупреждение о cookie', 'Полоска внизу экрана на всех страницах: текст со ссылкой на политику и кнопка. Здесь показана в потоке страницы',
          B.cookie_bar(demo=True), 'c-cookie', cls=code('.cookie', 'data-cookie', 'data-cookie-ok'),
          states='в разметке скрыта (' + code('hidden') + '); видна, пока посетитель не нажал «Понятно»: ' + code('html.has-cookie') + ', внизу футера место под полоску (' + code('--cookie-h')
          + '). Под открытым мобильным меню и окном заявки не показывается',
          js='стоит первой в ' + code('.page') + ', ставит ' + code('data-cookie') + ' и ' + code('data-cookie-ok') + ' (их нет в примере); после «Понятно» пишет ' + code('msg-cookie-ok') + ' в '
             + code('localStorage') + ' и больше не показывается'),
    ]


# ------------------------------------------------------------------ 9. Текст статьи
def g_article():
    rich = ('<div class="rich cmp-rich">%s<h2>Заголовок второго уровня</h2><p>%s <a href="#">Ссылка в тексте</a>. <strong>Выделенный текст.</strong> %s</p>'
            '<h3>Заголовок третьего уровня</h3><ul><li>Пункт списка</li><li>Пункт списка</li></ul><h4>Заголовок четвёртого уровня</h4>'
            '<ol><li>Нумерованный пункт</li><li>Нумерованный пункт</li></ol><blockquote>Цитата или важная мысль, выделенная в тексте.</blockquote></div>'
            % (B.art_lead('Лид — вступление крупнее обычного текста, первым в статье. ' + FT), FL, FT))
    return [
        # gen: rich_text(), article(), art_lead()
        R('Текст', 'Текст статьи, новости, акции, правовых страниц: лид, заголовки h2–h4, абзацы не шире 65 знаков, ссылки, списки, цитата. В текст ставятся и аккордеон, таблица, примечание, документы — без своей секции',
          rich, 'c-rich', cls=code('.rich', '.rich-lead', 'blockquote')),
        # gen: art_quote(text, who, role)
        R('Цитата с подписью', 'Слова человека: текст, имя и должность', '<div class="rich cmp-rich">%s</div>' % B.art_quote('Текст цитаты в одно-два предложения.', 'Имя Фамилия', 'Должность'), 'c-quote',
          cls=code('figure.rich-quote', 'figcaption')),
        # gen: art_figure(label, caption, ratio), art_video(label, caption)
        R('Фото и видео с подписью', 'На ширину колонки статьи, подпись под ними. Вертикальное фото (3:4, 2:3, 9:16) — не выше 60% экрана',
          '<div class="rich cmp-rich">%s%s%s</div>' % (B.art_figure('фото к статье, 16:9', 'Подпись к фото'), B.art_figure('вертикальное фото, 3:4', 'Вертикальное фото', '3x4'),
                                                     B.art_video('ролик к статье', 'Подпись к видео')), 'c-figure',
          cls=code('figure.rich-fig', '.rich-fig.is-v', '.rich-video')),
    ]


GROUPS = [('Основы', 'base', g_base), ('Кнопки и ссылки', 'buttons', g_buttons), ('Формы', 'forms', g_forms), ('Иконки', 'icons', g_icons),
          ('Навигация', 'nav', g_nav), ('Карточки', 'cards', g_cards), ('Содержимое', 'content', g_content), ('Медиа и окно', 'media', g_media),
          ('Текст статьи', 'article', g_article)]


def p_components():
    groups = [(t, a, fn()) for t, a, fn in GROUPS]
    toc = ''.join('<div><h2 class="h4"><a href="#%s">%s</a></h2><ul class="plain">%s</ul></div>' % (a, t, ''.join('<li><a href="#%s">%s</a></li>' % (rid, n) for rid, n, _ in rows))
                  for t, a, rows in groups)
    o = hero('C', 'Библиотека компонентов', lead='Кнопки, поля, иконки, карточки и другие элементы, из которых собраны секции. '
             'У каждого — где он стоит, классы, состояния и что делает скрипт; под примером раскрывается его HTML. '
             'Секции целиком — в <a href="%s">Библиотеке секций</a>' % L('blocks'))
    o += sec('<div class="toc cmp-toc">%s</div>' % toc)
    for t, a, rows in groups:
        o += ann('', t, a) + sec('<div class="cmp-list">%s</div>' % ''.join(h for _, _, h in rows))
    return o
