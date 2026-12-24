# -*- coding: utf-8 -*-
"""Главная страница. Новый визуальный стиль (ветка visual-style, 2026-12-22): темы секций, картинки в img/.

Темы: alt=False — серая, alt=True — белая; первый экран, отзывы и форма синие, футер тёмный; бирюзовый — только на синем и тёмном. Тексты и порядок секций — как в ветке design."""
from blocks import I, L, M, btn, head, hero_banner, icon_cards, img_cards, lead_form, reviews, steps, vs_table
from common import AGG_COLS, AGG_HEAD, AGG_PAIRS, CARDS, faq, partners_std, stats_std, REFUSE
from demo import NEWS, OFFERS_CLIENTS, REVIEWS_HOME


# что на картинках главной (для чтения с экрана): у тех же акций и новостей на других страницах пока заглушки со своими подписями
PICS = {'offer': ['рука держит тепловизор, на большом экране комната и бирюзовое пятно утечки тепла под окном', 'два одинаковых разводных ключа, второй перевязан бирюзовым бантом', 'рука держит ключи от квартиры с пустым бирюзовым ценником'],
        'news': ['колесо с литым диском и шипованной шиной крупным планом на узоре из букв М', 'шоссе с машинами, вид сверху, в центре эвакуатор везёт автомобиль, вокруг ступенчатый узор', 'рука держит телефон, на экране звонок от неизвестного, от телефона расходятся лучи']}
NEWS_V = (13, 13, 12)  # версии картинок новостей: ч/б вырезка на узоре из генератора (2026-12-24)
OFFER_V = (8, 8, 7)  # версии картинок акций: тот же приём, бирюзовая только сама выгода (2026-12-24)


def with_pics(items, key):
    """Карточки с картинками img/<key><номер>-v<версия>.webp: акции — OFFER_V, новости — NEWS_V; промпты, по которым они сделаны, — в shared/prompts.py."""
    return [dict(c, src='img/%s%d-v%d.webp' % (key, i, (NEWS_V if key == 'news' else OFFER_V)[i - 1]), img=PICS[key][i - 1]) for i, c in enumerate(items, 1)]


def svc_links(keys):
    """Ссылки направлений на сервисы (без цен, решение пользователя 2026-12-05)."""
    return [(CARDS[k]['title'], CARDS[k]['href']) for k in keys]


def p_main():
    h = hero_banner('Мастер, эвакуатор или юрист по одному звонку',
                lead='Выбираете сервис для дома, авто или жизни, платите один раз и получаете помощь, когда она понадобится.',
                buttons=[btn('Подобрать сервис', L('services'), 'primary'), btn('Уже есть сертификат', '#', 'secondary', M('cert'))],
                img='девушка в фирменном худи со стрелкой говорит по телефону, позади чёрно-белый город', src='img/hero-v15.webp')  # две кнопки (Д2); телефона под ними нет — он в шапке (решение пользователя 2026-12-06)
    drs = img_cards([
        dict(theme='white', pattern='realty', src='img/realty-v9.webp', img='современный жилой дом, 3:2', title='Для недвижимости', href=L('realty'),
             links=svc_links(['home-service', 'checkup', 'acceptance', 'appraisal'])),
        dict(theme='night', pattern='auto', src='img/auto-v9.webp', img='автомобиль, 3:2', title='Для авто', href=L('auto'),
             links=svc_links(['tech', 'lawyer', 'mechanic', 'commissioner', 'drive', 'tires'])),
        dict(theme='blue', pattern='life', src='img/life-v8.webp', img='юрист, портрет, 3:2', title='Для жизни', href=L('life'),
             links=svc_links(['fin', 'multi', 'expert', 'legal'])),
    ], id='directions', reveal=True, h=head('Все сервисы по направлениям', right='<a class="link-more" href="%s">Весь каталог <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % L('services')))
    st = steps([('Выбираете сервис', 'Позвоните или оставьте заявку, и мы подскажем подходящий.'), ('Получаете сертификат', 'Он приходит на e-mail после оплаты.'),
                ('Обращаетесь за помощью', 'Колл-центр принимает заявки круглосуточно.'), ('Специалист решает вопрос', 'Он звонит вам, согласует время и организует помощь.')],
               h=head('Как это работает', right='<a class="link-more" href="%s">Подробный порядок <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % L('howto')))
    # «Сравнение» (две карточки, как на «О компании») вместо «Медиа и текст» (решение пользователя 2026-12-06); ссылки «О компании» нет
    df = vs_table(AGG_COLS, AGG_PAIRS, alt=True, h=head(*AGG_HEAD))
    rv = reviews(REVIEWS_HOME, title='Отзывы клиентов', alt='blue')  # заголовок секции (Д12, решение пользователя 2026-12-06)
    pe = icon_cards([
        dict(theme='blue', ico=I('how_to_reg'), title='Продавать сервисы', text='Для банков, застройщиков, риелторов, автодилеров, страховых и других компаний.',
             list=['Комиссия за проданные сертификаты', 'Пакет сервисов под ваш продукт', 'Клиентов обслуживает МСГ'], button=btn('Стать партнёром', L('sales'), 'primary')),
        dict(theme='night', ico=I('build'), title='Выполнять услуги', text='Для СТО, компаний по приёмке и оценке недвижимости, ИП и самозанятых.',
             list=['Заявки от клиентов МСГ', 'Работа по договору', 'Сроки и требования к качеству указаны в SLA'], button=btn('Стать исполнителем', L('contractor'), 'primary')),
    ], id='for-partners', alt=True, h=head('Партнёрам'))
    nw = img_cards(with_pics(NEWS[:3], 'news'), demo=True, tease=True, h=head('Новости', right='<a class="link-more" href="%s">Все новости <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % L('news')))
    fq = faq([('Что такое сертификат МСГ?', 'Документ, по которому вы получаете помощь. В нём указаны номер, состав услуг, лимиты и срок.'),
              ('Где оформить сертификат?', 'Оставьте заявку на сайте или позвоните, и мы оформим его. Сервисы продают и наши партнёры: банки, застройщики, автодилеры, страховые компании.'),
              ('Сколько действует сертификат?', 'Обычно 1 год. Точный срок указан в сертификате.'),
              ('Кто приедет на помощь?', 'Мастера и механики МСГ или исполнители, которые работают с нами по договору. За результат отвечает МСГ.'),
              ('Что делать, если сервис не подошёл?', 'От него можно отказаться. ' + REFUSE)],
             title='Вопросы и ответы', link='<a class="link-more" href="%s">Все вопросы <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % L('faq'))
    # в карточках акций на главной только заголовок (решение пользователя 2026-12-22)
    pr = img_cards([dict(c, text=None) for c in with_pics(OFFERS_CLIENTS[:3], 'offer')], demo=True, tease=True, h=head('Акции', right='<a class="link-more" href="%s">Все акции <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % L('promo')))
    return (h + stats_std() + drs + st + df + rv + pr + fq + pe + partners_std(alt=True, bare=True) + nw
            + lead_form('Не знаете, какой сервис выбрать?', 'Опишите ситуацию, специалист перезвонит и подскажет сервис.', ['Бесплатная консультация', 'Ответим в течение 30 минут в рабочее время'], contact=False))
    # форма на главной без телефона: номер в футере сразу под ней (2026-12-23)
