# -*- coding: utf-8 -*-
"""Страница ошибки 404 «Такой страницы нет»."""
from blocks import L, PHONE, PHONE_TEL, btn
from common import search_box


def p_stub():
    return ('<section class="wrap stub"><span class="ico"><i class="ms" data-i="search" aria-hidden="true"></i></span><h1>Такой страницы нет</h1>'
            '<p class="lead">Возможно, она переехала или в адресе ошибка. Найдите сервис через поиск или позвоните.</p>%s'
            '<div class="phone-box"><a class="phone-big" href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span></div>%s</section>'
            % (search_box(), PHONE_TEL, PHONE, btn('Все сервисы', L('services'), 'primary')))
