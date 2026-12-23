# -*- coding: utf-8 -*-
"""Имена секций: сборка ставит каждой <section> атрибут data-section="<имя>", уникальный на странице.

По имени секцию называют в правках и ищут в коде, на вид и поведение оно не влияет.
Откуда берётся имя: свой data-section в разметке → id секции → заголовок (HEADINGS) → состав секции (PARTS) → section.
"""
import re

HEADINGS = {
    'Наши принципы': 'principles', 'Читайте также': 'related', 'Другие акции': 'related', 'Новости': 'news', 'Акции': 'promo',
    'Чем МСГ отличается от агрегатора': 'compare', 'Для недвижимости': 'real-estate', 'Для авто': 'auto', 'Для жизни': 'life',
    'Программы для партнёров': 'partners', 'Как принять участие': 'steps', 'Иногда эвакуатор не нужен': 'on-the-spot',
    'Пакет под ваш продукт': 'package',
}
# класс внутри секции → имя, по порядку: первый найденный
PARTS = [('faq-find', 'search'), ('rich art-body', 'article'), ('ct-row', 'contacts'), ('stats', 'stats'), ('steps', 'steps'), ('vs', 'compare'),
         ('rv', 'reviews'), ('logos', 'logos'), ('acc-box', 'faq'), ('partner', 'partners'), ('cta', 'cta'), ('lead-sec', 'form'),
         ('rich', 'text'), ('it', 'media-text'), ('grid', 'cards')]
TAG = re.compile(r'<section\b[^>]*>')


def _name(tag, body):
    m = re.search(r'\sid="([^"]+)"', tag)
    if m:
        return m.group(1)
    cls = re.search(r'class="([^"]*)"', tag)
    cls = cls.group(1).split() if cls else []
    for c in ('hero', 'cookie', 'stub'):
        if c in cls:
            return c
    h = re.search(r'<h[1-3][^>]*>(.*?)</h[1-3]>', body, re.S)
    text = ' '.join(re.sub(r'<[^>]+>', '', h.group(1)).replace('\xa0', ' ').split()) if h else ''
    if text in HEADINGS:
        return HEADINGS[text]
    for part, name in PARTS:
        if re.search(r'class="(?:%s)(?:[ "])' % re.escape(part), body):
            return name
    return 'section'


def name_sections(html):
    tags = list(TAG.finditer(html))
    used = {m.group(1) for t in tags for m in [re.search(r'\sdata-section="([^"]+)"', t.group(0))] if m}
    out, pos = [], 0
    for i, t in enumerate(tags):
        if ' data-section="' in t.group(0):
            continue
        base = name = _name(t.group(0), html[t.end():tags[i + 1].start() if i + 1 < len(tags) else len(html)])
        n = 2
        while name in used:
            name, n = '%s-%d' % (base, n), n + 1
        used.add(name)
        out += [html[pos:t.end() - 1], ' data-section="%s">' % name]
        pos = t.end()
    return ''.join(out) + html[pos:]
