# -*- coding: utf-8 -*-
"""Страница «Акции»: вкладки «Для клиентов» и «Для партнёров» (демо-контент: действующих акций от клиента нет)."""
import blocks as B
from blocks import L, head, hero, img_cards, lead_form, page_tabs, steps
from demo import OFFERS_CLIENTS, OFFERS_PARTNERS, OFFERS_NOTE, PROGRAMS


def clients():
    return img_cards(OFFERS_CLIENTS, demo=True, note=OFFERS_NOTE, pages=(1, 3))  # пагинация — демо: 3 страницы


def partners():
    st = steps([('Отправьте заявку', 'Укажите компанию и интересующую программу.'), ('Обсудите условия', 'Сервисный отдел расскажет, как участвовать.'), ('Запустите продажи', 'С поддержкой МСГ.')], alt=True, h=head('Как принять участие'))
    return (img_cards(OFFERS_PARTNERS, demo=True, note='Акции на странице демонстрационные, для согласования дизайна.',
                       h=head('Программы для партнёров', 'Ещё не продаёте сервисы МСГ? Сначала <a href="%s">станьте партнёром</a>.' % L('sales'))) + st
            + lead_form('Заявка на участие', 'Сервисный отдел МСГ свяжется с вашим менеджером.', kind='sales', id='form-partners', alt=False,
                        email=(B.PARTNER_MAIL, 'Сервисный отдел МСГ, ответим в течение 1 рабочего дня'),
                        extra=B.field('Программа', 'program', True, PROGRAMS, 'Выберите программу')))


def p_promo():
    h = hero('C', 'Акции', lead='Скидки и подарки для клиентов, программы для партнёров.')
    return h + page_tabs([('clients', 'Для клиентов', clients()), ('partners', 'Для партнёров', partners())])
