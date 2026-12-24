# -*- coding: utf-8 -*-
import blocks as B
from cities import TIRES
from blocks import (I, L, M, ph, head, sec, btn, check_list, hero, hero_banner, hero_banner_price, subnav, img_cards, img_text, tariff_table, data_table, vs_table, accordion, steps,
                    geography, gallery, reviews, documents, lead_form, cta, partner_block, partners_slider,
                    rich_text, note_block, ann, modal_html,
                    PHONE, PHONE_TEL, connect, icon_cards, stats, savings, payout,
                    yes_no, icon_cards, page_tabs)

# =================================================================== Глобальные элементы
# Навигация по аудиториям: один источник для шапки и футера.
# «Акции» и «О компании» — самостоятельные пункты меню без подменю.
# Партнёрские пункты — только в «Партнёрам» и названы так, как их назвал клиент на встрече
# (две разные группы: продающие продукты и исполнители).
# каждый пункт — (название, имя страницы)
NAV_CLIENTS = [('Как получить сервис', 'howto'), ('Вопросы и ответы', 'faq')]
NAV_PARTNERS = [('Стать партнёром по продажам', 'sales'), ('Стать исполнителем услуг', 'contractor')]
NAV_INFO = [('Контакты', 'contacts'), ('Правовая информация и документы', 'docs'), ('О компании', 'about'), ('Новости', 'news')]
NAV_AUTO = [('Техпомощь на дороге', 'roadside'), ('Автоюрист', 'lawyer'), ('Консультация автомеханика', 'mechanic'),
            ('Аварийный комиссар', 'commissioner'), ('Рули с выгодой', 'drive'), ('Гарантия на шины и диски', 'tires')]  # «Шиномонтаж» — секция на странице «Гарантия на шины и диски», в меню и карточках его нет
NAV_LIFE = [('Финансовый защитник', 'fin'), ('МультиЗащита', 'multi'), ('Личный эксперт для самозанятых', 'expert'), ('Юридическая помощь', 'legal')]


def lead_btn(active, page, kind):
    """«Оставить заявку» в шапке и футере. На партнёрских страницах сразу открывает «Партнёрство» с подходящей заявкой."""
    m = M('partner', who='contractor' if page == 'contractor' else 'sales') if active == 'partners' else M('buy')
    return btn('Оставить заявку', '#', kind, m)


def search_box():
    return ('<div class="search"><span class="search-ico"><i class="ms" data-i="search" aria-hidden="true"></i></span>'
           '<input type="search" placeholder="Поиск по сервисам" aria-label="Поиск по сервисам">'
           '<div class="search-drop"><p class="caption">Популярные запросы</p><div class="search-chips">'
           '<a class="chip" href="%s">Сантехник</a><a class="chip" href="%s">Электрик</a><a class="chip" href="%s">Приёмка квартиры</a>'
           '<a class="chip" href="%s">Оценка для ипотеки</a><a class="chip" href="%s">Эвакуатор</a></div>'
           '<p class="caption">Сервисы</p><div class="search-res">'
           '<a href="%s"><span>Домовой сервис</span><span class="caption">Недвижимость</span></a>'
           '<a href="%s"><span>Чекап недвижимости</span><span class="caption">Недвижимость</span></a>'
           '<a href="%s"><span>Техпомощь на дороге</span><span class="caption">Авто</span></a></div>'
           '<a class="search-all" href="%s">Все сервисы <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a></div></div>'
           % (L('home-service'), L('home-service'), L('acceptance'), L('appraisal'), L('roadside'),
              L('home-service'), L('checkup'), L('roadside'), L('services')))


# =================================================================== Шапка (вариант H1a-4 с демо-страницы, принят 2026-12-05)
# Логотип, меню в белой капсуле по центру, справа кнопки телефона (окно контактов) и поиска и «Оставить заявку».
# Разделы: «Сервисы», «Клиентам», «Партнёрам», «Компания» («Информация» и «О компании» вместе), «Акции».
# Описания сервисов — из карточек (CARDS), описания остальных пунктов — черновые (не тексты клиента).
HX_SVC = [('Недвижимость', 'Сервисы для недвижимости', 'realty', ('home-service', 'checkup', 'acceptance', 'appraisal')),
          ('Авто', 'Сервисы для авто', 'auto', ('tech', 'lawyer', 'mechanic', 'commissioner', 'drive', 'tires')),
          ('Жизнь', 'Сервисы для жизни', 'life', ('fin', 'multi', 'expert', 'legal'))]
HX_ICON = {'home-service': 'home_repair_service', 'checkup': 'fact_check', 'acceptance': 'key', 'appraisal': 'request_quote',
           'tech': 'car_crash', 'lawyer': 'balance', 'mechanic': 'build', 'commissioner': 'assignment', 'drive': 'sell', 'tires': 'tire_repair',
           'fin': 'shield_lock', 'multi': 'verified_user', 'expert': 'badge', 'legal': 'gavel'}
# пункт меню: (название, ключ ссылки, описание)
HX_LINKS = {'howto': ('Как получить сервис', 'howto', 'Подключение и вызов специалиста'),
            'faq': ('Вопросы и ответы', 'faq', 'Ответы на частые вопросы'),
            'sales': ('Стать партнёром по продажам', 'sales', 'Предлагайте сервисы МСГ своим клиентам'),
            'contractor': ('Стать исполнителем услуг', 'contractor', 'Выполняйте заявки клиентов МСГ'),
            'about': ('О компании', 'about', ''),
            'news': ('Новости', 'news', ''),
            'contacts': ('Контакты', 'contacts', ''),
            'docs': ('Правовая информация и документы', 'docs', '')}
HX_MENU = [('clients', 'Клиентам', ('howto', 'faq')),
           ('partners', 'Партнёрам', ('sales', 'contractor')),
           ('company', 'Компания', ('about', 'news', 'contacts', 'docs'))]
# раздел шапки по активному пункту страницы (build.py)
HX_SEC = {'services': 'services', 'clients': 'clients', 'partners': 'partners', 'info': 'company', 'about': 'company', 'promo': 'promo'}


def hx_logo():
    """Логотип клиента; высота задаётся в стилях (в строке шапки 40–64px, в мобильном меню 40–44px)."""
    return ('<a class="hx-logo" href="%s" aria-label="МультиСервисГарант, на главную">'
            '<img src="../shared/assets/msg-logo.svg" alt=""></a>' % L('home'))


def hx_all(text='Все сервисы', k='services'):
    return '<a class="hx-all" href="%s">%s%s</a>' % (L(k), text, I('chevron_right'))


# Логотип мессенджера MAX (решение пользователя 2026-12-06, исключение из правила «иконки — Material Symbols»): одноцветный, цвет — currentColor.
# Других мессенджеров нет (ответ клиента от 16.12.2026). Знак из брендбука go.max.ru/brandbook (max-dark.zip, контур без градиента).
# Перекраска знака MAX в синий в брендбуке не предусмотрена — согласовать с клиентом.
BRAND_MAX = '<svg class="brand" viewBox="0 0 100 100" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M50.7571 0.261719C78.2929 0.261719 99.8857 22.5974 99.8857 50.1474C99.8857 77.6974 77.6071 99.4903 51.0214 99.4903C41.5857 99.4903 37.0143 98.1617 29.65 92.9474C29.1429 92.5903 28.45 92.6831 28.0214 93.1403C22.3571 99.1831 7.85 103.426 7.18571 95.176C7.18571 80.7903 0 71.4474 0 49.876C0 21.5546 23.2214 0.261719 50.7571 0.261719ZM51.5286 24.8117C38.4643 24.126 28.2643 33.1974 26.0143 47.3831C24.15 59.1332 27.45 73.4546 30.2786 74.176C31.4786 74.4832 34.3571 72.276 36.4571 70.2974C36.85 69.926 37.45 69.8617 37.9071 70.1474C41.1786 72.1474 44.8786 73.6474 48.9571 73.8617C62.3714 74.5617 74.2571 64.0617 74.9643 50.6474C75.6643 37.2331 64.9429 25.5046 51.5286 24.8046V24.8117Z"/></svg>'


def hx_contacts():
    """Окно контактов по клику на иконку телефона: на компьютере — под иконкой, на телефоне — шторка снизу.
    Мессенджер — MAX (ответ клиента от 16.12.2026), ссылка на аккаунт пока неизвестна; соцсетей в материалах нет."""
    return ('<div class="hx-cont" id="hx-cont" role="dialog" aria-label="Контакты" hidden>'
            '<button type="button" class="hx-cont-x" data-hx-cont-close aria-label="Закрыть">%s</button>'
            '<a class="hx-tel" href="tel:%s">%s</a>'
            '<p class="caption">Круглосуточно, бесплатно по России</p>'
            '<a class="btn btn-primary hx-cont-call" href="tel:%s">%sПозвонить</a>'
            '<div class="hx-cont-dl">'
            '<p><a href="mailto:info@msgrf.ru">info@msgrf.ru</a></p>'
            '<p class="hx-msgr"><a href="#" aria-label="MAX">%s</a></p>'
            '<p>ул. Тверская, д. 16, стр. 1, БЦ «Галерея Актёр», офис Б-804<br>Будни, 09:00–18:00</p>'
            '</div>%s</div>' % (I('close'), PHONE_TEL, PHONE, PHONE_TEL, I('call'), BRAND_MAX, hx_all('Все контакты', 'contacts')))


def hx_search():
    """Поиск — окно поверх страницы: только поле с иконкой и кнопка закрытия."""
    return ('<div class="hx-search" hidden><div class="hx-s-in" role="dialog" aria-label="Поиск">'
            '<label class="hx-s-field">%s<input type="search" placeholder="Найти сервис или услугу" aria-label="Найти сервис или услугу">'
            '<button type="button" class="hx-s-x" data-hx-close aria-label="Закрыть">%s</button></label>'
            '</div></div>' % (I('search'), I('close')))


def header(active='services', page=''):
    """Шапка: прилипает к верху, при прокрутке вниз прячется, вверх появляется; без подложки.
    Меню раскрывается при наведении: сервисы — широкое окно по центру, «Клиентам», «Партнёрам», «Компания» — узкое под пунктом.
    Когда капсуле не хватает места, пункты по одному уходят в «Ещё» (Акции, Компания, Партнёрам, Клиентам).
    До 959px: логотип, телефон, поиск, «Оставить заявку» (скрывается, когда не помещается) и бургер; меню на весь экран, разделы аккордеоном.
    Текущий раздел и текущая страница отмечены синим."""
    sec = HX_SEC.get(active, '')
    here = '../%s/index.html' % page

    def cur(href):
        return ' is-cur" aria-current="page' if href == here else ''

    def prod(k):
        c = CARDS[k]
        return ('<a class="hx-prod%s" href="%s">%s<span><b>%s</b><small>%s</small></span></a>'
                % (cur(c['href']), c['href'], I(HX_ICON[k]), c['title'], c['desc'].rstrip('.')))

    def link(key, desc=True):
        t, k, d = HX_LINKS[key]
        return ('<a class="hx-prod%s" href="%s"><span><b>%s</b>%s</span></a>'
                % (cur(L(k)), L(k), t, '<small>%s</small>' % d if desc and d else ''))

    def item(key, title, extra=''):
        return ('<button type="button" class="hx-item%s%s" data-hx="%s" aria-expanded="false" aria-haspopup="true">%s%s</button>'
                % (extra, ' is-cur' if key == sec else '', key, title, I('expand_more')))
    pill = (item('services', 'Сервисы') + ''.join(item(k, t) for k, t, _ in HX_MENU)
            + '<a class="hx-item%s" data-k="promo" href="%s">Акции</a>' % (' is-cur' if sec == 'promo' else '', L('promo'))
            + item('more', 'Ещё', ' hx-more-btn'))
    # окна: сервисы тремя группами; «Клиентам», «Партнёрам», «Компания» — одна колонка без иконок, у «Компании» без описаний;
    # «Ещё» — только разделы, которые не поместились в капсулу (группы с подзаголовками, пункты без описаний)
    groups = ''.join('<div><a class="hx-head" href="%s">%s%s</a>%s</div>' % (L(key), long, I('chevron_right'), ''.join(prod(k) for k in keys))
                     for _, long, key, keys in HX_SVC)
    panes = '<div class="hx-pane" data-pane="services"><div class="hx-svc3">%s</div>%s</div>' % (groups, hx_all())
    panes += ''.join('<div class="hx-pane" data-pane="%s" data-w="%d"><div class="hx-col">%s</div></div>'
                     % (k, 380 if k == 'company' else 400, ''.join(link(x) for x in keys)) for k, _, keys in HX_MENU)
    secs = ''.join('<div class="hx-more-sec" data-sec="%s" hidden><p class="hx-head">%s</p>%s</div>'
                   % (k, t, ''.join(link(x, desc=False) for x in keys)) for k, t, keys in HX_MENU)
    secs += ('<div class="hx-more-sec" data-sec="promo" hidden><a class="hx-prod%s" href="%s"><span><b>Акции</b></span></a></div>'
             % (cur(L('promo')), L('promo')))
    panes += '<div class="hx-pane" data-pane="more" data-w="380"><div class="hx-col hx-more-col">%s</div></div>' % secs

    # мобильное меню: разделы аккордеоном (плюс и минус, как в аккордеоне сайта), сервисы по группам с иконками, внизу заявка и колл-центр
    def acc(key, title, body):
        pm = ('<span class="hx-pm" aria-hidden="true"><i class="ms ms-b acc-pm hx-plus" data-i="add"></i>'
              '<i class="ms ms-b acc-pm hx-minus" data-i="remove"></i></span>')
        return ('<details class="hx-acc"><summary><span%s>%s</span>%s</summary><div class="hx-acc-b">%s</div></details>'
                % (' class="is-cur"' if key == sec else '', title, pm, body))

    def ln(t, href, ic=''):
        return '<a class="hx-m-ln%s" href="%s">%s<span>%s</span></a>' % (cur(href), href, I(ic) if ic else '', t)
    svc = ''.join('<div class="hx-m-grp"><p class="hx-m-h"><a href="%s">%s%s</a></p><div class="hx-m-grid">%s</div></div>'
                  % (L(key), long, I('chevron_right'), ''.join(ln(CARDS[k]['title'], CARDS[k]['href'], HX_ICON[k]) for k in keys))
                  for _, long, key, keys in HX_SVC) + hx_all()
    body = acc('services', 'Сервисы', svc) + ''.join(acc(k, t, ''.join(ln(HX_LINKS[x][0], L(HX_LINKS[x][1])) for x in keys)) for k, t, keys in HX_MENU)
    body += '<a class="hx-m-plain%s" href="%s">Акции</a>' % (' is-cur' if sec == 'promo' else '', L('promo'))
    mnav = ('<div class="hx-mnav" id="hx-mnav" role="dialog" aria-label="Меню" hidden><div class="hx-m-top">%s'
            '<button type="button" class="hx-ico" data-hx-menu-close aria-label="Закрыть меню">%s</button></div>'
            '<nav class="hx-m-body" aria-label="Основное меню">%s</nav>'
            '<div class="hx-m-foot">%s<a class="hx-tel" href="tel:%s">%s</a><p class="caption">Круглосуточно, бесплатно по России</p></div></div>'
            % (hx_logo(), I('close'), body, lead_btn(active, page, 'primary'), PHONE_TEL, PHONE))

    # кнопка телефона: иконка и номер колл-центра (Д1, решение пользователя 2026-12-06); номер скрывает скрипт, когда строке шапки
    # не хватает места (класс no-num), до 959px — всегда только иконка
    phone = ('<div class="hx-cont-wrap"><button type="button" class="hx-ico hx-phone" data-hx-cont aria-expanded="false" aria-controls="hx-cont" '
             'aria-label="Контакты, %s">%s<span class="hx-ph-num" aria-hidden="true">%s</span></button>'
             '<div class="hx-cont-bg" data-hx-cont-close></div>%s</div>' % (PHONE, I('call'), PHONE, hx_contacts()))
    burger = ('<button type="button" class="hx-ico hx-burger" data-hx-menu aria-expanded="false" aria-controls="hx-mnav" '
              'aria-label="Открыть меню">%s</button>' % I('menu'))
    return ('<header class="hx"><div class="wrap hx-bar">%s<nav class="hx-pill" aria-label="Основное меню">%s</nav>'
            '<div class="hx-right">%s<button type="button" class="hx-ico" data-hx-search aria-label="Поиск">%s</button>%s%s</div>'
            '<div class="hx-drop">%s</div></div>%s</header><div class="hx-dim"></div>%s'
            % (hx_logo(), pill, phone, I('search'), lead_btn(active, page, 'primary').replace('class="btn', 'class="hx-lead btn', 1),
               burger, panes, mnav, hx_search()))


def crumbs(items):
    # текущую страницу не показываем; на мобильных CSS оставляет только предыдущий раздел
    # список ссылок <ol>; разделитель «/» рисует CSS (диктор его не читает)
    out = ''.join('<li><a href="%s">%s</a></li>' % (href, t) for t, href in items[:-1])
    return '<nav class="wrap crumbs" aria-label="Хлебные крошки"><ol>%s</ol></nav>' % out


SHOW_LAB = True  # ссылка на демо-страницу вариантов; сборка выключает её, когда вариантов нет (страница lab тогда не собирается)


def footer(active='', page=''):
    """Футер — тёмная полоса на всю ширину экрана, содержимое в ширину контента: колонки разделов сайта, после промежутка «Контакты»;
    внизу слева крупный логотип и под ним копирайт, справа столбиком служебные ссылки."""
    def col(title, items, cls=''):
        return '<div%s><h2 class="ftr-h">%s</h2><ul class="plain">%s</ul>' % (cls, title, ''.join('<li><a href="%s">%s</a></li>' % (u, t) for t, u in items))
    links = lambda items: [(t, L(k)) for t, k in items]
    cols = ''.join(c + '</div>' for c in [
        col('Наши сервисы', [('Все сервисы', L('services')), ('Сервисы для недвижимости', L('realty')), ('Сервисы для авто', L('auto')),
                             ('Сервисы для жизни', L('life')), ('Акции', L('promo'))]),
        col('Клиентам', links(NAV_CLIENTS)), col('Партнёрам', links(NAV_PARTNERS)), col('Информация', links(NAV_INFO))])
    contacts = ('<div class="ftr-contacts"><h2 class="ftr-h">Контакты</h2><ul class="plain"><li><a class="ftr-tel" href="tel:%s">%s</a></li>'
                '<li><a href="mailto:info@msgrf.ru">info@msgrf.ru</a></li></ul>%s</div>' % (PHONE_TEL, PHONE, lead_btn(active, page, 'secondary')))
    legal = ''.join('<li><a href="%s">%s</a></li>' % x for x in [(L('privacy'), 'Политика обработки персональных данных'),
                                                                 (L('consent'), 'Согласие на обработку персональных данных'),
                                                                 (L('blocks'), 'Библиотека секций (для команды)'),
                                                                 (L('components'), 'Библиотека компонентов (для команды)')]
                    + ([(L('lab'), 'Демо-страница вариантов (временно)')] if SHOW_LAB else []))
    return ('<footer class="ftr"><div class="ftr-card"><div class="ftr-cols">%s%s</div><div class="ftr-bottom">'
            '<div class="ftr-brand"><a class="ftr-logo" href="%s" aria-label="МультиСервисГарант, на главную"><img src="../shared/assets/msg-logo.svg" alt=""></a>'
            '<p>© 2026 ООО «МультиСервисГарант»</p></div>'
            '<div class="ftr-legal"><ul class="plain">%s</ul></div></div></div></footer>'
            % (cols, contacts, L('home'), legal))


# «Чем МСГ отличается от агрегатора» (секция «Сравнение», vs_table) — на главной и «О компании».
# Текст утверждён пользователем 2026-12-06 (docs/text-review-2026-12/about-aggregators-правка.md); гарантия, компенсация и ВСК клиентом не подтверждены
AGG_HEAD = ('Чем МСГ отличается от агрегатора', 'Агрегатор помогает найти мастера, а МСГ организует помощь и отвечает за результат')
AGG_COLS = ['Агрегатор', 'МСГ']
AGG_PAIRS = [
    (('Ищете мастера сами', 'Сравниваете исполнителей, цены и отзывы'),
     ('Достаточно позвонить', 'Колл-центр принимает заявку круглосуточно и подбирает специалиста')),
    (('Договор с частным мастером', 'Условия у каждого исполнителя свои'),
     ('Договор с компанией', 'С ООО «МультиСервисГарант» из экосистемы САО «ВСК»')),
    (('Проверяете сами', 'Об опыте мастера судите по отзывам'),
     ('Проверенные исполнители', 'Проверяем опыт, образование и допуски, сроки и качество закреплены в SLA')),
    (('Риск качества на вас', 'Если что-то пошло не так, разбираетесь с мастером сами'),
     ('МСГ отвечает за результат', 'Если что-то пошло не так, звоните в колл-центр МСГ, а не мастеру')),
    (('Гарантия как договоритесь', 'Ущерб от работ возмещает мастер, если согласится'),
     ('Гарантия 1 год и компенсация', 'На работы по Домовому сервису, а если исполнитель повредил имущество, МСГ возместит ущерб'))]


HOME = ('Главная', None)
def C(*items):
    base = [('Главная', L('home'))]
    return crumbs(base + list(items))


# =================================================================== Общие данные
# Цены «Рули с выгодой», «Гарантии на шины», «Шиномонтажа», «МультиЗащиты», «Личного эксперта» и «Юридической помощи» — демо.
def get_cards():
  return {
    'home-service': dict(title='Домовой сервис', cat='Сервисы для недвижимости', catkey='realty',
                         desc='Сантехник, электрик, слесарь, уборка и юрист по одному сертификату.',
                         price='от 5 000 ₽ <small>/ год</small>',
                         img='мастер-сантехник в квартире клиента, 3:2', href=L('home-service')),
    'checkup': dict(title='Чекап недвижимости', cat='Сервисы для недвижимости', catkey='realty',
                    desc='Эксперт проверит жильё перед покупкой или арендой.',
                    price='15 000 ₽ <small>/ единоразово</small>',
                    img='эксперт осматривает электрощиток, 3:2', href=L('checkup')),
    'acceptance': dict(title='Приёмка от застройщика', cat='Сервисы для недвижимости', catkey='realty',
                       desc='Специалист проверит квартиру до подписания акта приёма-передачи.',
                       price='12 900 ₽ <small>/ единоразово</small>',
                       img='специалист с лазерным нивелиром в новостройке, 3:2', href=L('acceptance')),
    'appraisal': dict(title='Оценка недвижимости', cat='Сервисы для недвижимости', catkey='realty',
                      desc='Отчёт о рыночной стоимости для банка по ФЗ-135.',
                      price='5 000 ₽ <small>/ единоразово</small>',
                      img='оценщик фотографирует квартиру, 3:2', href=L('appraisal')),
    'tech': dict(title='Техпомощь на дороге', cat='Сервисы для авто', catkey='auto',
                 desc='Эвакуатор, подменный автомобиль, запуск двигателя, замена колеса и юрист.',
                 price='от 5 000 ₽ <small>/ на 1 год</small>',
                 img='эвакуатор на трассе, 3:2', href=L('roadside')),
    'lawyer': dict(title='Автоюрист', cat='Сервисы для авто', catkey='auto',
                   desc='Консультации при ДТП, помощь с документами и возмещением ущерба.',
                   img='юрист консультирует водителя по телефону, 3:2', href=L('lawyer')),
    'mechanic': dict(title='Консультация автомеханика', cat='Сервисы для авто', catkey='auto',
                     desc='По телефону поможет понять причину неисправности и подскажет, что делать.',
                     img='автомеханик говорит по телефону у открытого капота, 3:2', href=L('mechanic')),
    'commissioner': dict(title='Аварийный комиссар', cat='Сервисы для авто', catkey='auto',
                         desc='Приедет на место ДТП, поможет оформить документы и зафиксировать обстоятельства.',
                         img='аварийный комиссар оформляет документы рядом с двумя автомобилями, 3:2', href=L('commissioner')),
    'drive': dict(title='Рули с выгодой', cat='Сервисы для авто', catkey='auto',
                  desc='Скидки в автосервисах, помощь на дороге и страхование.',
                  price='9 900 ₽ <small>/ на 1 год</small>',
                  img='автомобиль на подъёмнике в автосервисе, 3:2', href=L('drive')),
    'tires': dict(title='Гарантия на шины и диски', cat='Сервисы для авто', catkey='auto',
                  desc='Отремонтируем или заменим повреждённые шины и диски.',
                  price='4 900 ₽ <small>/ на 1 год</small>',
                  img='мастер меняет колесо, 3:2', href=L('tires')),
    'fin': dict(title='Финансовый защитник', cat='Сервисы для жизни', catkey='life',
                desc='Юридическая защита от мошенников и консультации по финансам.',
                price='от 5 000 ₽ <small>/ на 1 год</small>',
                img='человек проверяет уведомление в смартфоне, 3:2', href=L('fin')),
    'multi': dict(title='МультиЗащита', cat='Сервисы для жизни', catkey='life',
                  desc='Юрист, налоговый эксперт, помощь с работой и техникой.',
                  price='6 900 ₽ <small>/ на 1 год</small>',
                  img='пара обсуждает документы с консультантом по видеосвязи, 3:2', href=L('multi')),
    'expert': dict(title='Личный эксперт для самозанятых', cat='Сервисы для жизни', catkey='life',
                   desc='Консультации по налогам, праву, учёту и развитию своего дела.',
                   price='7 900 ₽ <small>/ на 5 месяцев</small>',
                   img='самозанятый мастер за ноутбуком, 3:2', href=L('expert')),
    'legal': dict(title='Юридическая помощь', cat='Сервисы для жизни', catkey='life',
                  desc='Консультации и документы по личным правовым вопросам.',
                  price='4 900 ₽ <small>/ на 1 год</small>',
                  img='юрист разбирает договор с клиентом, 3:2', href=L('legal')),
  }


class _Cards(object):
    def __getitem__(self, k):
        return get_cards()[k]


CARDS = _Cards()


def realty_cards():
    return [CARDS[k] for k in ('home-service', 'checkup', 'acceptance', 'appraisal')]


RELATED_ALL = {'realty': ('realty', 'Все сервисы для недвижимости'), 'auto': ('auto', 'Все сервисы для авто'),
               'life': ('life', 'Все сервисы для жизни')}


def auto_cards():
    return [CARDS[k] for k in ('tech', 'lawyer', 'mechanic', 'commissioner', 'drive', 'tires')]


def life_cards():
    return [CARDS[k] for k in ('fin', 'multi', 'expert', 'legal')]


def related(keys, alt=False, group='realty'):
    """«Связанные сервисы»: только сервисы того же направления (group), без текущего."""
    page, text = RELATED_ALL[group]
    # «Карточки с фото», как в каталогах; сноски о ценах под карточками нет (решение пользователя 2026-12-06)
    return img_cards([CARDS[k] for k in keys], id='related', alt=alt,
                         h=head('Связанные сервисы', right='<a class="link-more" href="%s">%s <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % (L(page), text)))


# Общие цифры компании, одинаковые на всех страницах
FIGURES = [('500 000+', 'клиентов с 2023 года'), ('500+', 'исполнителей работают по договору с МСГ'),
           ('24/7', 'работает колл&#8209;центр'), ('9,5+', 'индекс удовлетворённости клиентов (CSI)')]


def stats_std(alt=False):
    """«Цифры»: общие цифры компании."""
    return stats(FIGURES, alt=alt)


# Страницы возврата на сайте нет (ответ клиента от 16.12.2026): на вопрос об отказе везде один короткий ответ
REFUSE = 'Позвоните или напишите нам. Условия указаны в правилах сервиса.'


def faq(items, ask=True, **kw):
    """«Вопросы и ответы»: аккордеон с кнопкой «Задать свой вопрос» под заголовком (ask=False — без неё, ask='partner' — для партнёров)."""
    return accordion(items, ask=ask, **kw)


# «Почему МСГ»: вводная одинаковая на всех страницах (решение пользователя 2026-12-05).
# Карточка фактов о компании («Отвечаем по договору», «Проверяем исполнителей», «В экосистеме САО «ВСК»»), место под графику
# и ссылка «Подробнее о МСГ» убраны (Д8, решение пользователя 2026-12-06).
WHY_LEAD = 'Вы заключаете договор с компанией, а не с частным мастером. Мы подбираем специалиста и отвечаем за результат.'


def why(items, alt=False, title='Почему выбирают МСГ', id='why'):
    """«Почему выбирают МСГ» на страницах сервисов и каталогах: секция «Карточки с иконкой», вводная и до 4 преимуществ сервиса.
    Своя секция why_block удалена из библиотеки (решение пользователя 2026-12-06)."""
    return icon_cards(items[:4], h=head(title, WHY_LEAD), id=id, alt=alt)


def partner_card():
    """Вход для партнёров на каталогах физлиц: партнёрский блок в серой карточке, на белой секции."""
    return partner_block('Продаёте недвижимость, автомобили или финансовые продукты?',
                         'Предлагайте клиентам сервисы МСГ вместе со своим продуктом и получайте комиссию.',
                         [(I('payments'), 'Комиссия за проданные сервисы', 'Условия обсуждаем индивидуально.'),
                          (I('inventory_2'), 'Пакет под ваш продукт', 'Подберём сервисы и схему продаж для вашей аудитории.'),
                          (I('how_to_reg'), 'Клиентам помогает МСГ', 'Заявки, качество и претензии на нашей стороне.')],
                         kicker='Партнёрам', button=btn('Условия для партнёров', L('sales')), card=True)


# Чекап, приёмка и оценка работают в одних и тех же городах (решение пользователя 2026-12-03)
REALTY_CITIES = ['Воронеж', 'Екатеринбург', 'Ижевск', 'Казань', 'Краснодар', 'Москва и область', 'Нижний Новгород', 'Новосибирск',
                 'Омск', 'Пенза', 'Ростов-на-Дону', 'Рязань', 'Санкт-Петербург', 'Саратов', 'Тверь', 'Тула', 'Тюмень', 'Ульяновск',
                 'Челябинск', 'Ярославль']


def geo_russia(service, lead, none, note=None, alt=False):
    """Города у сервисов, которые работают по всей России: поиск и тот же список, что у «Гарантии на шины и диски»."""
    return B.geography(TIRES, 'Работаем по всей России', lead, note=note, id='geo', alt=alt, search=True, data='russia', none=none,
                       button=btn('Спросить о моём городе', '#', 'secondary', M('ask', service, fields=['city'])),
                       pick=btn('Оформить сервис', '#', 'primary', M('buy', service), sm=True))


def partners_std(alt=False, button=True, bare=False):
    """«Логотипы» с кнопкой «Стать партнёром» (на самой странице «Стать партнёром по продажам» — button=False;
    bare=True — без заголовка, подзаголовка и кнопки, только лента: главная, решение пользователя 2026-12-05)."""
    if bare:
        return partners_slider(None, None, ['партнёр %d' % i for i in range(1, 9)], id='partners', alt=alt)
    return partners_slider('Наши партнёры', 'Банки, застройщики, риелторы и автодилеры добавляют сервисы МСГ к своим продуктам',
                           ['партнёр %d' % i for i in range(1, 9)], id='partners', alt=alt,
                           button=btn('Стать партнёром', L('sales')) if button else None)


POLICY_DOC = ('Политика обработки персональных данных', 'PDF, 180 КБ, редакция от 15.06.2026', L('privacy'))


def docs_std(name):
    return documents([('Правила оказания услуг «%s»' % name, 'PDF, 320 КБ, редакция от 01.09.2026'),
                      ('Публичная оферта', 'PDF, 210 КБ, редакция от 01.09.2026'), POLICY_DOC],
                     id='docs', h=head('Документы'))


# Оферты от клиента (ответ от 16.12.2026, knowledge/client-answers/questions-2026-12-16.md): временные, файлы он обновит сам на готовом сайте.
# Карточки названы по сервису, хотя внутри файлов другие названия; дата — из текста документа. У чекапа и приёмки один файл.
_CODE = 'https://portal.msgrf.ru/~'
SERVICE_DOCS = {
    'checkup': ('Оферта «Чекап недвижимости»', 'PDF', '483 КБ', '01.12.2025', _CODE + 'phJON'),
    'acceptance': ('Оферта «Приёмка от застройщика»', 'PDF', '483 КБ', '01.12.2025', _CODE + 'phJON'),
    'tires': ('Оферта «Гарантия на шины и диски»', 'PDF', '596 КБ', '29.05.2026', _CODE + 'Tdf1v'),
    'fin': ('Правила «Финансовый защитник»', 'DOCX', '63 КБ', '29.05.2026', _CODE + 'OxO3h'),
    'multi': ('Правила «МультиЗащита»', 'DOCX', '39 КБ', '01.11.2026', _CODE + '7YzCS'),
    'expert': ('Оферта «Личный эксперт для самозанятых»', 'DOCX', '61 КБ', '04.09.2026', _CODE + '1055y'),
}


def service_doc(key):
    """Карточка присланной оферты для documents()."""
    title, kind, size, date, href = SERVICE_DOCS[key]
    return dict(title=title, type=kind, size=size, date='от ' + date, href=href)


def docs_offer(key, policy=False):
    """Секция «Документы» с присланной офертой сервиса; policy=True — рядом политика обработки данных."""
    return documents([service_doc(key)] + ([POLICY_DOC] if policy else []), id='docs', h=head('Документы'))


REVIEWS = [
    ('Анна Петрова', 'Москва', 'Домовой сервис', 'Ночью потёк смеситель. Позвонила, утром приехал сантехник, всё заменил. '
     'Стоимость сказали заранее, ничего не доплачивала.', 'август 2026'),
    ('Игорь Смирнов', 'Казань', 'Чекап недвижимости', 'Перед покупкой квартиры эксперт нашёл старую проводку и протечку '
     'под ванной. Со сметой на руках сбили цену с продавцом.', 'июль 2026'),
    ('Мария Ким', 'Санкт-Петербург', 'Приёмка от застройщика', 'Специалист нашёл 27 замечаний, застройщик всё исправил '
     'до подписания акта. Без скандалов и судов.', 'июнь 2026'),
    ('Дмитрий Орлов', 'Екатеринбург', 'Оценка недвижимости', 'Отчёт подготовили за два дня и сами отправили в банк. '
     'Мне только документы передать.', 'май 2026'),
]
