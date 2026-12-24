# -*- coding: utf-8 -*-
"""Главная страница."""
from blocks import I, L, M, btn, head, hero_banner, icon_cards, img_cards, lead_form, reviews, steps, vs_table
from common import AGG_COLS, AGG_HEAD, AGG_PAIRS, CARDS, faq, partners_std, stats_std, REFUSE
from demo import NEWS, OFFERS_CLIENTS, REVIEWS_HOME


def svc_links(keys):
    """Ссылки направлений на сервисы (без цен, решение пользователя 2026-12-05)."""
    return [(CARDS[k]['title'], CARDS[k]['href']) for k in keys]


def p_main():
    h = hero_banner('Мастер, эвакуатор или юрист по одному звонку',
                lead='Выбираете сервис для дома, авто или жизни, платите один раз и получаете помощь, когда она понадобится.',
                buttons=[btn('Подобрать сервис', L('services'), 'primary'), btn('Уже есть сертификат', '#', 'secondary', M('cert'))],
                img='помощь дома, на дороге и в жизни')  # две кнопки (Д2); телефона под ними нет — он в шапке (решение пользователя 2026-12-06)
    drs = img_cards([
        dict(img='мастер за работой в квартире, 3:2', title='Для недвижимости', href=L('realty'),
             links=svc_links(['home-service', 'checkup', 'acceptance', 'appraisal'])),
        dict(img='эвакуатор на трассе, 3:2', title='Для авто', href=L('auto'),
             links=svc_links(['tech', 'lawyer', 'mechanic', 'commissioner', 'drive', 'tires'])),
        dict(img='консультация юриста по видеосвязи, 3:2', title='Для жизни', href=L('life'),
             links=svc_links(['fin', 'multi', 'expert', 'legal'])),
    ], id='directions', h=head('Все сервисы по направлениям', right='<a class="link-more" href="%s">Весь каталог <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % L('services')))
    st = steps([('Выбираете сервис', 'Позвоните или оставьте заявку, и мы подскажем подходящий.'), ('Получаете сертификат', 'Он приходит на e-mail после оплаты.'),
                ('Обращаетесь за помощью', 'Колл-центр принимает заявки круглосуточно.'), ('Специалист решает вопрос', 'Он звонит вам, согласует время и организует помощь.')],
               alt=True, h=head('Как это работает', right='<a class="link-more" href="%s">Подробный порядок <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % L('howto')))
    # «Сравнение» (две карточки, как на «О компании») вместо «Медиа и текст» (решение пользователя 2026-12-06); ссылки «О компании» нет
    df = vs_table(AGG_COLS, AGG_PAIRS, h=head(*AGG_HEAD))
    rv = reviews(REVIEWS_HOME, title='Отзывы клиентов', alt=True)  # заголовок секции (Д12, решение пользователя 2026-12-06)
    pe = icon_cards([
        dict(ico=I('how_to_reg'), title='Продавать сервисы', text='Для банков, застройщиков, риелторов, автодилеров, страховых и других компаний.',
             list=['Комиссия за проданные сертификаты', 'Пакет сервисов под ваш продукт', 'Клиентов обслуживает МСГ'], button=btn('Стать партнёром', L('sales'), 'primary')),
        dict(ico=I('build'), title='Выполнять услуги', text='Для СТО, компаний по приёмке и оценке недвижимости, ИП и самозанятых.',
             list=['Заявки от клиентов МСГ', 'Работа по договору', 'Сроки и требования к качеству указаны в SLA'], button=btn('Стать исполнителем', L('contractor'), 'primary')),
    ], id='for-partners', alt=True, h=head('Партнёрам'))
    nw = img_cards(NEWS[:3], demo=True, h=head('Новости', right='<a class="link-more" href="%s">Все новости <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % L('news')))
    fq = faq([('Что такое сертификат МСГ?', 'Документ, по которому вы получаете помощь. В нём указаны номер, состав услуг, лимиты и срок.'),
              ('Где оформить сертификат?', 'Оставьте заявку на сайте или позвоните, и мы оформим его. Сервисы продают и наши партнёры: банки, застройщики, автодилеры, страховые компании.'),
              ('Сколько действует сертификат?', 'Обычно 1 год. Точный срок указан в сертификате.'),
              ('Кто приедет на помощь?', 'Мастера и механики МСГ или исполнители, которые работают с нами по договору. За результат отвечает МСГ.'),
              ('Что делать, если сервис не подошёл?', 'От него можно отказаться. ' + REFUSE)],
             title='Вопросы и ответы', link='<a class="link-more" href="%s">Все вопросы <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % L('faq'))
    pr = img_cards(OFFERS_CLIENTS[:3], demo=True, h=head('Акции', right='<a class="link-more" href="%s">Все акции <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % L('promo')))
    return (h + stats_std() + drs + st + df + rv + pr + fq + pe + partners_std(alt=True, bare=True) + nw
            + lead_form('Не знаете, какой сервис выбрать?', 'Опишите ситуацию. Специалист перезвонит и подскажет сервис.', ['Бесплатная консультация', 'Ответим в течение 30 минут в рабочее время']))
