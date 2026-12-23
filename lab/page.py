# -*- coding: utf-8 -*-
"""Демо-страница вариантов (временная). Здесь показываем варианты секций до выбора пользователя.
Удалять только после того, как закончим подбор вариантов для всех секций, или по просьбе пользователя.
2026-12-05: варианты по референсам пользователя из Figma (файл «МСГ (MSG)», страница Page 1). Все восемь утверждены и перенесены на страницы:
карточки с иконкой, цифры, призыв к действию, отзывы, логотипы, футер, галерея, список городов.
2026-12-05: шапка H1a-4 принята и перенесена в common.py. Сейчас вариантов нет.
Вспомогательное: variant() — вкладки с данными страниц, page_data() — данные из page.py страницы,
calls() — аргументы, с которыми страница вызывает секцию (данные берутся с настоящих страниц без копирования),
cfg_block() — исходный блок с окном «Настройки»."""
import importlib.util
import os
import re

import blocks as BL
from lib_settings import cfg_block

MOB = 'https://mobbin.com/sites/sections/'
FIGMA = 'https://www.figma.com/design/5miRzCACV0iwdrnZTjgQt4/'
DESIGN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ================================================================ Служебная разметка вариантов
def label(code, title, idea, refs):
    """refs — [(название, id в Mobbin), ...] или строка (референс не из Mobbin)."""
    if isinstance(refs, str):
        r = 'Референс: %s' % refs
    else:
        r = 'Примеры в Mobbin: ' + ', '.join('<a href="%s%s" target="_blank" rel="noopener">%s</a>' % (MOB, i, n) for n, i in refs)
    return ('<div class="lab-v"><div class="wrap"><p class="lab-code">%s</p><div><h3>%s</h3><p>%s</p><p class="lab-refs">%s</p></div></div></div>'
            % (code, title, idea, r))


def variant(code, title, idea, refs, sets, render):
    """Вариант с переключателем данных: одна вкладка = данные одной страницы сайта (sets — список dict с ключом name)."""
    chips = ''.join('<button type="button" class="chip%s" role="tab" aria-selected="%s" data-tab="%d">%s</button>'
                    % (' is-active' if k == 0 else '', 'true' if k == 0 else 'false', k, d['name']) for k, d in enumerate(sets))
    panels = ''.join('<div data-panel="%d"%s>%s</div>' % (k, '' if k == 0 else ' hidden', render(d)) for k, d in enumerate(sets))
    return ('<div class="lab-var ann-stop" data-tabs>%s<div class="lab-sets"><div class="wrap"><span>Данные страницы:</span>'
            '<div class="tab-chips" role="tablist">%s</div></div></div>%s</div>' % (label(code, title, idea, refs), chips, panels))


def part(title, text):
    return '<div class="lab-part ann-stop"><div class="wrap"><h2>%s</h2><p class="lead">%s</p></div></div>' % (title, text)


def _load(folder):
    spec = importlib.util.spec_from_file_location('lab_src_' + folder.replace('-', '_'), os.path.join(DESIGN, folder, 'page.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def page_data(folder, name):
    """Данные с настоящей страницы (переменная модуля её page.py), без копирования."""
    return getattr(_load(folder), name)


def calls(folder, fn, name):
    """Все вызовы секции name на странице: [(args, kwargs), ...]. Страница собирается с подменённой функцией секции."""
    mod, got = _load(folder), []

    def rec(*a, **k):
        got.append((a, k))
        return ''
    setattr(mod, name, rec)
    getattr(mod, fn)()
    return got


def src(anchor, name, demo, bg=True):
    """Исходный блок: как секция выглядит сейчас, с окном «Настройки», как в библиотеке."""
    return cfg_block(anchor, 'Исходный блок: ' + name, *demo, bg=bg)


# ================================================================ Страница
def fig_ref(section):
    return '<a href="%s" target="_blank" rel="noopener">Figma, секция «%s»</a>' % (FIGMA, section)


def p_lab():
    return ('<section class="sec lab-intro"><div class="wrap"><h1>Демо-страница вариантов</h1>'
            '<p class="lead">Временная страница: варианты секций до выбора. Сейчас вариантов нет: «Сравнение» в виде двух карточек утверждено и перенесено на страницу «О компании»</p></div></section>')
