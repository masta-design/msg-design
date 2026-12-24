/* МСГ — дизайн, интерактив. Без зависимостей.
   Файл разбит на независимые блоки по компонентам: каждый в своей функции (function () { … })(),
   блок можно убрать, если компонента на сайте нет. Порядок: якоря и подменю, предупреждение о cookie, окно заявки и формы, видео, аккордеоны,
   список городов, вкладки, копирование, слайдеры, библиотека секций (только для команды), калькулятор выплаты,
   шапка, пагинация, содержание статьи. */

/* ---------- Якоря внутри страницы и подсветка подменю ---------- */
(function () {
  'use strict';
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a) return;
    var href = a.getAttribute('href');
    if (href === '#') { e.preventDefault(); return; }
    var el = document.getElementById(href.slice(1));
    if (!el) return;
    e.preventDefault();
    var hdr = document.querySelector('.hx'), sn = document.querySelector('.subnav'), top = el.getBoundingClientRect().top;
    // шапка прячется при прокрутке вниз и появляется при прокрутке вверх: место под неё нужно только по пути вверх
    var y = top + window.pageYOffset - (hdr && top < 0 ? hdr.offsetHeight : 0) - (sn ? sn.offsetHeight : 0) - 8;
    window.scrollTo({ top: y, behavior: 'smooth' });
  });

  var links = document.querySelectorAll('.subnav a.sn');
  /* активный пункт всегда в зоне видимости ленты */
  function reveal(link) {
    var strip = link.parentElement;
    if (strip.scrollWidth <= strip.clientWidth) return;
    var s = strip.getBoundingClientRect(), l = link.getBoundingClientRect();
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    strip.scrollBy({ left: l.left - s.left - (s.width - l.width) / 2, behavior: reduce ? 'auto' : 'smooth' });
  }
  if (links.length && 'IntersectionObserver' in window) {
    var map = {};
    links.forEach(function (l) { var t = document.getElementById(l.getAttribute('href').slice(1)); if (t) map[t.id] = l; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && map[en.target.id]) {
          links.forEach(function (l) { l.classList.remove('is-active'); });
          map[en.target.id].classList.add('is-active');
          reveal(map[en.target.id]);
        }
      });
    }, { rootMargin: '-200px 0px -60% 0px' });
    Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
  }
  /* затухание по краям ленты показывает, что пункты есть за пределами экрана; для мыши — стрелки по краям */
  document.querySelectorAll('.subnav').forEach(function (nav) {
    var strip = nav.querySelector('.wrap');
    function sync() {
      nav.classList.toggle('more-l', strip.scrollLeft > 1);
      nav.classList.toggle('more-r', strip.scrollLeft + strip.clientWidth < strip.scrollWidth - 1);
    }
    strip.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync);
    /* стрелки сдвигают ленту на две трети ширины; видны только при мыши (06-responsive.css) */
    ['l', 'r'].forEach(function (side) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'sn-arr ' + side;
      b.setAttribute('aria-label', side === 'l' ? 'Предыдущие разделы' : 'Следующие разделы');
      b.innerHTML = '<i class="ms" data-i="' + (side === 'l' ? 'chevron_left' : 'chevron_right') + '" aria-hidden="true"></i>';
      b.addEventListener('click', function () {
        var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        strip.scrollBy({ left: (side === 'l' ? -1 : 1) * strip.clientWidth * 2 / 3, behavior: reduce ? 'auto' : 'smooth' });
      });
      nav.appendChild(b);
    });
    sync();
  });
})();

/* ---------- Предупреждение о cookie: видно, пока посетитель не нажал «Понятно»; ответ помнит localStorage ---------- */
(function () {
  'use strict';
  var KEY = 'msg-cookie-ok', root = document.documentElement, bar = document.querySelector('[data-cookie]');
  if (!bar) return;
  try { if (localStorage.getItem(KEY)) return; } catch (e) { /* хранилище закрыто: показываем каждый раз */ }
  // пока полоска видна, внизу страницы остаётся место под неё (--cookie-h), чтобы она не закрывала конец футера
  function room() { root.style.setProperty('--cookie-h', bar.offsetHeight + 'px'); }
  bar.hidden = false;
  root.classList.add('has-cookie');
  room();
  window.addEventListener('resize', room);
  bar.querySelector('[data-cookie-ok]').addEventListener('click', function () {
    try { localStorage.setItem(KEY, '1'); } catch (e) { /* не запомнили — покажем на следующей странице */ }
    window.removeEventListener('resize', room);
    bar.hidden = true;
    root.classList.remove('has-cookie');
  });
})();

/* ---------- Окно заявки и формы ---------- */
(function () {
  'use strict';
  /* показать части формы, у которых в атрибуте attr есть value (способ ответа, вид партнёрской заявки) */
  function showParts(root, attr, value) {
    root.querySelectorAll('[' + attr + ']').forEach(function (x) { x.hidden = x.getAttribute(attr).split(' ').indexOf(value) < 0; });
  }

  /* Ошибка поля: красная рамка (.field.err), текст «Заполните поле» под полем (.err-msg), aria-invalid и aria-describedby.
     Снимается, как только поле заполнено. У галочки согласия текста нет: фокус переходит на неё */
  function describe(inp, id, on) {
    var ids = (inp.getAttribute('aria-describedby') || '').split(' ').filter(function (x) { return x && x !== id; });
    if (on) ids.push(id);
    if (ids.length) inp.setAttribute('aria-describedby', ids.join(' ')); else inp.removeAttribute('aria-describedby');
  }
  function setErr(inp, bad) {
    if (bad) inp.setAttribute('aria-invalid', 'true'); else inp.removeAttribute('aria-invalid');
    var field = inp.closest('.field');
    if (!field) return;
    field.classList.toggle('err', bad);
    var msg = field.querySelector('.err-msg'), id = (inp.id || inp.name) + '-err';
    if (bad && !msg) {
      msg = document.createElement('p');
      msg.className = 'err-msg';
      msg.id = id;
      msg.textContent = 'Заполните поле';
      inp.insertAdjacentElement('afterend', msg);
    }
    if (!bad && msg) msg.remove();
    describe(inp, id, bad);
  }
  function isEmpty(inp) { return inp.type === 'checkbox' ? !inp.checked : !inp.value.trim(); }
  function clearErrors(root) {
    root.querySelectorAll('[aria-invalid="true"]').forEach(function (x) { setErr(x, false); });
  }

  document.addEventListener('submit', function (e) {
    var f = e.target.closest('form.form');
    if (!f) return;
    e.preventDefault();
    var first = null;
    f.querySelectorAll('[required]').forEach(function (inp) {
      if (!inp.offsetParent) return; // поле скрыто (другая вкладка окна, другой способ ответа)
      var bad = isEmpty(inp);
      setErr(inp, bad);
      if (bad && !first) first = inp;
    });
    if (first) { first.focus(); return; }
    f.parentElement.classList.add('is-done');
  });
  function recheck(e) {
    var inp = e.target;
    if (inp.getAttribute && inp.getAttribute('aria-invalid') === 'true' && !isEmpty(inp)) setErr(inp, false);
  }
  document.addEventListener('input', recheck);
  document.addEventListener('change', recheck);
  document.addEventListener('click', function (e) {
    var r = e.target.closest('[data-reset]');
    if (r) { var w = r.closest('.form-wrap'); if (w) w.classList.remove('is-done'); }
  });

  /* части формы: способ ответа, вид партнёрской заявки */
  document.addEventListener('change', function (e) {
    var t = e.target;
    if (t.name === 'reply') showParts(t.closest('form'), 'data-reply', t.value);
    if (t.name === 'who') showParts(t.closest('.fw-partner'), 'data-who', t.value);
  });

  /* кнопка подставляет вариант в список формы на странице: data-pick="имя поля=вариант" */
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-pick]');
    if (!b) return;
    var p = b.getAttribute('data-pick').split('='), s = document.querySelector('main select[name="' + p[0] + '"]');
    if (s) s.value = p[1];
  });

  /* ----- Окно «Оставить заявку»: открывает любая кнопка с data-modal ----- */
  var modal = document.getElementById('modal');
  if (!modal) return;
  var box = modal.querySelector('.modal-box');
  var tabs = [].slice.call(modal.querySelectorAll('.mtabs [role="tab"]'));
  var opened = null;  // чем открыли окно: вкладка, заголовок, сервис
  var back = null;    // кнопка, которая открыла окно: на неё возвращается фокус после закрытия
  var MODAL_TEXT = {
    buy: ['Оставить заявку', 'Перезвоним, ответим на вопросы и поможем подобрать сервис'],
    cert: ['Получить помощь', 'Укажите номер сертификата, и мы организуем помощь'],
    partner: ['Стать партнёром', 'Сервисный отдел МСГ свяжется с вами и обсудит условия'],
    ask: ['Задать вопрос', 'Ответим удобным для вас способом']
  };
  function setMode(mode) {
    box.classList.toggle('mode-cert', mode === 'cert');
    box.classList.toggle('mode-partner', mode === 'partner');
    box.classList.toggle('mode-ask', mode === 'ask');
    // «Партнёрство»: вид заявки задаёт кнопка, которой открыли окно
    if (mode === 'partner' && opened && opened.who) {
      var r = modal.querySelector('input[name="who"][value="' + opened.who + '"]');
      if (r) { r.checked = true; showParts(modal.querySelector('.fw-partner'), 'data-who', r.value); }
    }
    // заголовок окна — текст нажатой кнопки; после переключения вкладки — название действия
    modal.querySelector('#modal-t').textContent = (opened && opened.tab === mode && opened.title) || MODAL_TEXT[mode][0];
    modal.querySelector('#modal-s').textContent = mode === 'buy' && opened && opened.service
      ? 'Перезвоним, ответим на вопросы и назовём точную цену' : MODAL_TEXT[mode][1];
    // вкладки: выбранная в порядке Tab, остальные — стрелками (шаблон WAI для вкладок)
    tabs.forEach(function (b) {
      var on = b.getAttribute('data-mtab') === mode;
      b.classList.toggle('is-active', on);
      b.setAttribute('aria-selected', on ? 'true' : 'false');
      b.tabIndex = on ? 0 : -1;
    });
  }
  function openModal(opts, from) {
    opts = opts || {};
    back = from || document.activeElement;
    modal.querySelectorAll('.form-wrap').forEach(function (w) { w.classList.remove('is-done'); });
    clearErrors(modal);
    opened = { tab: opts.tab || 'buy', title: opts.title, service: opts.service, who: opts.who };
    setMode(opened.tab);

    // выбранный сервис, тариф и акция — в скрытые поля формы (на экране не показываются)
    var lines = { service: (opts.service || '') + (opts.tariff ? ', тариф «' + opts.tariff + '»' : ''), promo: opts.promo || '' };
    modal.querySelectorAll('input[type="hidden"][name="service"], input[type="hidden"][name="promo"]').forEach(function (x) { x.value = lines[x.name]; });
    // дополнительные поля, которые нужны этому сервису
    var need = (opts.fields || '').split(' ');
    modal.querySelectorAll('.extras').forEach(function (x) {
      x.hidden = !opts.fields;
      x.querySelectorAll('[data-extra]').forEach(function (y) { y.hidden = need.indexOf(y.getAttribute('data-extra')) < 0; });
    });
    if (opts.city) modal.querySelectorAll('input[name="city"]').forEach(function (x) { x.value = opts.city; });
    modal.classList.add('is-open');
    // страница под окном недоступна для фокуса и диктора; прокрутка заблокирована без сдвига (место под полосу прокрутки остаётся)
    document.querySelectorAll('.page').forEach(function (p) { p.inert = true; });
    document.documentElement.classList.add('modal-lock');
    setTimeout(function () {
      var f = modal.querySelector(opened.tab === 'ask' ? '.fw-ask input[name="name"]' : opened.tab === 'partner' ? 'input[name="who"]:checked' : '.fw-main input[name="name"]');
      if (f) f.focus();
    }, 30);
  }
  function closeModal() {
    if (!modal.classList.contains('is-open')) return;
    modal.classList.remove('is-open');
    document.querySelectorAll('.page').forEach(function (p) { p.inert = false; });
    document.documentElement.classList.remove('modal-lock');
    if (back && document.contains(back)) back.focus();
    back = null;
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-modal]');
    if (t) {
      e.preventDefault();
      openModal({ tab: t.getAttribute('data-modal-tab'), service: t.getAttribute('data-modal-service'), tariff: t.getAttribute('data-modal-tariff'),
        fields: t.getAttribute('data-modal-fields'), title: t.textContent.trim(), city: t.getAttribute('data-modal-city'),
        promo: t.getAttribute('data-modal-promo'), who: t.getAttribute('data-modal-who') }, t);
      return;
    }
    if (e.target === modal || e.target.closest('.modal-x') || e.target.closest('#modal [data-close]')) { closeModal(); return; }
    var mt = e.target.closest('.mtabs [role="tab"]');
    if (mt) setMode(mt.getAttribute('data-mtab'));
  });
  document.addEventListener('keydown', function (e) {
    if (!modal.classList.contains('is-open')) return;
    if (e.key === 'Escape') { closeModal(); return; }
    // вкладки окна: стрелки, Home и End переключают и переводят фокус
    var cur = tabs.indexOf(e.target), n = tabs.length;
    if (cur >= 0 && /^(ArrowLeft|ArrowRight|Home|End)$/.test(e.key)) {
      e.preventDefault();
      var i = e.key === 'Home' ? 0 : e.key === 'End' ? n - 1 : (cur + (e.key === 'ArrowRight' ? 1 : -1) + n) % n;
      setMode(tabs[i].getAttribute('data-mtab'));
      tabs[i].focus();
      return;
    }
    // ловушка фокуса: Tab с последнего элемента окна — на первый, Shift+Tab с первого — на последний
    if (e.key !== 'Tab') return;
    var list = [].filter.call(box.querySelectorAll('a[href],button:not([disabled]),input:not([disabled]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex="-1"])'),
      function (x) { return x.offsetParent && x.tabIndex >= 0 && !(x.type === 'radio' && !x.checked); });
    if (!list.length) return;
    var first = list[0], last = list[list.length - 1];
    if (e.shiftKey && (document.activeElement === first || !box.contains(document.activeElement))) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && (document.activeElement === last || !box.contains(document.activeElement))) { e.preventDefault(); first.focus(); }
  });
})();

/* ---------- Видео: запуск по кнопке play (в дизайне — только смена состояния кнопки) ---------- */
(function () {
  'use strict';
  document.addEventListener('click', function (e) {
    var p = e.target.closest('.hero-video .ph-play');
    if (!p) return;
    var on = p.closest('.hero-video').classList.toggle('is-playing');
    p.querySelector('.ms').setAttribute('data-i', on ? 'pause' : 'play_arrow');
    p.querySelector('.ph-play-t').textContent = on ? 'Пауза' : 'Смотреть видео';
  });
})();

/* ---------- Аккордеоны: в мобильном меню открыт один раздел; «Раскрыть все» и «Закрыть все» ---------- */
(function () {
  'use strict';
  document.addEventListener('toggle', function (e) {
    var d = e.target;
    if (d.tagName !== 'DETAILS' || !d.open) return;
    var grp = d.closest('.acc[data-single]');
    if (!grp) return;
    grp.querySelectorAll(':scope > details').forEach(function (x) { if (x !== d) x.open = false; });
  }, true);
  // кнопки внутри секции действуют на её список; кнопки в .faq-tools («Вопросы и ответы») — на все вопросы страницы, кроме скрытых поиском
  function cards(b) {
    var scope = b.closest('.faq-tools') ? document.querySelector('main') : b.closest('.acc-box');
    return Array.prototype.filter.call(scope.querySelectorAll('.acc details'), function (d) { return !d.hidden && !d.closest('section[hidden]'); });
  }
  function state(b) {
    var list = cards(b), on = list.filter(function (d) { return d.open; }).length;
    b.disabled = on === (b.getAttribute('data-acc-all') === 'open' ? list.length : 0);
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-acc-all]');
    if (!b) return;
    var sec = b.closest('section'), open = b.getAttribute('data-acc-all') === 'open';
    cards(b).forEach(function (d) { d.open = open; });
    // после закрытия секция короче: возвращаем к её началу, если оно выше экрана
    if (!open && sec.getBoundingClientRect().top < 0) sec.scrollIntoView({ behavior: 'instant' });
  });
  // кнопка неактивна, если делать ей нечего: всё уже раскрыто или закрыто
  function sync(box) { box.querySelectorAll('[data-acc-all]').forEach(state); }
  document.addEventListener('toggle', function (e) {
    var box = e.target.closest('.acc-box');
    if (box) sync(box);
    document.querySelectorAll('.faq-tools').forEach(sync);
  }, true);
  document.querySelectorAll('.faq-tools').forEach(sync);

  /* «Вопросы и ответы»: поиск по словам. Вопрос виден, если в нём (заголовок и ответ) есть все слова запроса;
     найденные вопросы раскрываются сами (от 2 букв в запросе); когда поле очищено, раскрыто то же, что до поиска;
     группа без совпадений скрывается; ничего не нашлось — сообщение и кнопка «Задать вопрос».
     Крестик в поле (иконка close) очищает поиск; свой крестик браузера у поля скрыт */
  function faqFind(f) {
    var words = f.value.toLowerCase().replace(/ё/g, 'е').split(/\s+/).filter(Boolean), any = false;
    var auto = words.join('').length >= 2;
    var x = f.parentNode.querySelector('[data-find-x]');
    if (x) x.hidden = !f.value;
    document.querySelectorAll('main .acc-side .acc details').forEach(function (d) {
      var t = d.textContent.toLowerCase().replace(/ё/g, 'е');
      d.hidden = !words.every(function (w) { return t.indexOf(w) >= 0; });
      if (!('was' in d.dataset)) d.dataset.was = d.open ? '1' : '';
      d.open = auto ? !d.hidden : !!d.dataset.was;
      if (!words.length) delete d.dataset.was;
    });
    document.querySelectorAll('main section:has(.acc-cards)').forEach(function (s) {
      var show = !!s.querySelector('.acc details:not([hidden])');
      s.hidden = !show;
      any = any || show;
    });
    document.getElementById('faq-empty').hidden = any;
    document.querySelectorAll('.faq-tools').forEach(sync);
  }
  document.addEventListener('input', function (e) {
    var f = e.target.closest('[data-faq-find]');
    if (f) faqFind(f);
  });
  document.addEventListener('click', function (e) {
    var x = e.target.closest('[data-find-x]');
    if (!x) return;
    var f = x.parentNode.querySelector('input');
    f.value = '';
    faqFind(f);
    f.focus();
  });
})();

/* ---------- Список городов (geography): длинные списки из файла данных, «Показать все города», поиск, выбранный город ---------- */
(function () {
  'use strict';
  /* длинные списки лежат в shared/assets/cities.js (window.MSG_CITIES), в странице — пустой <ul data-cities="ключ"> */
  var DATA = window.MSG_CITIES || {};
  document.querySelectorAll('ul[data-cities]').forEach(function (ul) {
    var pick = ul.hasAttribute('data-pick');
    (DATA[ul.getAttribute('data-cities')] || []).forEach(function (city) {
      var li = document.createElement('li');
      if (pick) {
        var b = document.createElement('button');
        b.type = 'button';
        b.setAttribute('data-city', '');
        b.setAttribute('aria-pressed', 'false');
        b.textContent = city;
        li.appendChild(b);
      } else li.textContent = city;
      ul.appendChild(li);
    });
  });

  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-more]');
    if (!b) return;
    b.closest('.geo-wrap').querySelector('.cities').classList.remove('more');
    b.remove();
  });

  /* поле «Ваш город» показывает, какие услуги там есть; exact — клик по городу в списке: только этот город, без похожих */
  function geoShow(sec, value, exact) {
    var res = sec.querySelector('.geo-res'), pick = sec.querySelector('.geo-pick');
    var norm = function (s) { return s.toLowerCase().replace(/ё/g, 'е').replace(/ /g, ' ').trim(); };
    var q = norm(value);
    res.textContent = '';
    if (q.length < 2) return;
    var names = Array.prototype.map.call(sec.querySelectorAll('[data-tab]'), function (b) { return b.firstChild.textContent.trim(); });
    if (!names.length) names = ['Услуга доступна'];
    var hits = {};
    sec.querySelectorAll('.geo-wrap').forEach(function (p, i) {
      p.querySelectorAll('.cities li').forEach(function (li) {
        var n = norm(li.textContent);
        if (exact ? n === q : n.indexOf(q) === 0) (hits[li.textContent] = hits[li.textContent] || {})[i] = true;
      });
    });
    var list = Object.keys(hits).sort(function (a, b) { return a.localeCompare(b, 'ru'); }).slice(0, 4);
    list.forEach(function (city) {
      var box = document.createElement('div'), b = document.createElement('b'), ul = document.createElement('ul');
      box.className = 'geo-hit';
      b.textContent = city;
      names.forEach(function (n, i) {
        var li = document.createElement('li');
        li.textContent = n;
        if (!hits[city][i]) li.className = 'off';
        ul.appendChild(li);
      });
      box.appendChild(b); box.appendChild(ul);
      if (pick) {
        var act = pick.content.firstElementChild.cloneNode(true);
        act.setAttribute('data-modal-city', city.replace(/ /g, ' '));
        box.appendChild(act);
      }
      res.appendChild(box);
    });
    if (!list.length) {
      var none = document.createElement('div'), p = document.createElement('p'), act = sec.querySelector('.geo-btn .btn');
      none.className = 'geo-hit geo-none';
      p.textContent = sec.querySelector('[data-geo-find]').getAttribute('data-none') || 'В этом городе услуги нет';
      none.appendChild(p);
      if (act) none.appendChild(act.cloneNode(true));
      res.appendChild(none);
    }
  }
  function clearPicked(sec) {
    sec.querySelectorAll('[data-city].is-picked').forEach(function (b) { b.classList.remove('is-picked'); b.setAttribute('aria-pressed', 'false'); });
  }
  document.addEventListener('input', function (e) {
    if (!e.target.matches('[data-geo-find]')) return;
    var sec = e.target.closest('section');
    clearPicked(sec);
    geoShow(sec, e.target.value);
  });
  /* клик по городу: карточка города; повторный клик по выбранному закрывает её */
  document.addEventListener('click', function (e) {
    var c = e.target.closest('[data-city]');
    if (!c) return;
    var sec = c.closest('section'), find = sec.querySelector('[data-geo-find]');
    if (c.classList.contains('is-picked')) {
      clearPicked(sec);
      find.value = '';
      sec.querySelector('.geo-res').textContent = '';
      return;
    }
    clearPicked(sec);
    c.classList.add('is-picked'); c.setAttribute('aria-pressed', 'true');
    var name = c.textContent.replace(/ /g, ' ');
    find.value = name;
    geoShow(sec, name, true);
    var go = sec.querySelector('.geo-res .btn');
    if (go) go.focus({ preventScroll: true });
    // карточка города выше списка: если она не видна, прокручиваем к заголовку секции
    var head = sec.querySelector('.sec-head');
    if (head.getBoundingClientRect().top < parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop)) head.scrollIntoView({ behavior: 'smooth' });
  });
})();

/* ---------- Вкладки: чипы [data-tabs], ссылка с якорем открывает вкладку страницы, вкладки тарифов на телефоне ---------- */
(function () {
  'use strict';
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-tabs] [data-tab]');
    if (!b) return;
    var box = b.closest('[data-tabs]'), k = b.getAttribute('data-tab');
    // только свои вкладки и панели: вложенные [data-tabs] (вкладки внутри панели) не трогаем
    var own = function (x) { return x.closest('[data-tabs]') === box; };
    box.querySelectorAll('[data-tab]').forEach(function (x) {
      if (!own(x)) return;
      var on = x === b;
      x.classList.toggle('is-active', on);
      x.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    box.querySelectorAll('[data-panel]').forEach(function (p) { if (own(p)) p.hidden = p.getAttribute('data-panel') !== k; });
    // вкладки тарифов на телефоне: выбранная прокручивается в середину ленты; страница остаётся на месте
    if (b.closest('.tf-tabs')) {
      var bar = b.parentNode;
      bar.scrollTo({ left: b.offsetLeft - (bar.clientWidth - b.offsetWidth) / 2, behavior: 'smooth' });
    }
  });
  function openPageTab() {
    var b = location.hash && document.querySelector('.page-tabs [data-tab-id="' + location.hash.slice(1) + '"]');
    if (b) b.click();
  }
  window.addEventListener('hashchange', openPageTab);
  setTimeout(openPageTab, 0);
  // «Новости»: ссылка-рубрика из статьи (?topic=Советы) открывает список, отобранный по этой рубрике
  var topic = new URLSearchParams(location.search).get('topic');
  if (topic) document.querySelectorAll('.cards-filter [data-tab]').forEach(function (b) {
    if (b.textContent.trim() === topic) b.click();
  });
})();

/* ---------- Копирование: data-copy="текст" копирует текст; пустой data-copy — строки таблицы рядом с кнопкой
   («Название: значение»): строки .dt-line секции («Таблица условий») или .ct-req блока («Контакты», реквизиты) ---------- */
(function () {
  'use strict';
  function rows(b) {
    var scope = b.closest('.ct-row') || b.closest('section') || document;
    return Array.prototype.map.call(scope.querySelectorAll('.dt-line, .ct-req'), function (r) {
      var c = Array.prototype.map.call(r.children, function (x) { return x.textContent.trim(); });
      return c[0] + ': ' + c.slice(1).join(', ');
    }).join('\n');
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-copy]');
    if (!b || !navigator.clipboard) return;
    var text = b.getAttribute('data-copy') || rows(b);
    var t = b.querySelector('span') || b, label = t.dataset.label || (t.dataset.label = t.textContent);
    navigator.clipboard.writeText(text).then(function () {
      t.textContent = 'Скопировано';
      setTimeout(function () { t.textContent = label; }, 2000);
    });
  });
})();

/* ---------- Слайдеры ---------- */
(function () {
  'use strict';
  function initSlider(s) {
    var track = s.querySelector('.slider-track');
    var prev = s.querySelector('.slider-prev'), next = s.querySelector('.slider-next');
    var dotsBox = s.querySelector('.dots');
    var items = track.children;
    function per() { return Math.max(1, Math.round(track.clientWidth / (items[0] ? items[0].getBoundingClientRect().width : 1))); }
    function pagesCount() { return Math.max(1, items.length - per() + 1); }
    function idx() { var w = items[0] ? items[0].getBoundingClientRect().width + 24 : 1; return Math.round(track.scrollLeft / w); }
    function go(i) {
      var w = items[0].getBoundingClientRect().width + 24;
      track.scrollTo({ left: Math.max(0, Math.min(i, pagesCount() - 1)) * w, behavior: 'smooth' });
    }
    function build() {
      if (!dotsBox) return;
      dotsBox.innerHTML = '';
      var n = pagesCount();
      for (var i = 0; i < n; i++) { var d = document.createElement('button'); d.className = 'dot'; d.setAttribute('aria-label', 'Слайд ' + (i + 1)); (function (k) { d.onclick = function () { go(k); }; })(i); dotsBox.appendChild(d); }
      sync();
    }
    function sync() {
      var i = idx(), n = pagesCount();
      if (prev) prev.disabled = i <= 0;
      if (next) next.disabled = i >= n - 1;
      if (dotsBox) Array.prototype.forEach.call(dotsBox.children, function (d, k) { d.classList.toggle('is-active', k === i); });
      var nav = s.querySelector('.slider-nav');
      if (nav) nav.style.display = n <= 1 ? 'none' : '';
      var thumbs = s.parentElement.querySelectorAll('.gal-thumbs button');
      thumbs.forEach(function (t, k) { t.classList.toggle('is-active', k === i); });
    }
    if (prev) prev.onclick = function () { go(idx() - 1); };
    if (next) next.onclick = function () { go(idx() + 1); };
    track.addEventListener('scroll', function () { window.requestAnimationFrame(sync); }, { passive: true });
    s.parentElement.querySelectorAll('.gal-thumbs button').forEach(function (t, k) { t.onclick = function () { go(k); }; });
    s._build = build;
    build();
  }
  var sliders = document.querySelectorAll('.slider');
  sliders.forEach(initSlider);
  window.addEventListener('resize', function () { sliders.forEach(function (s) { s._build && s._build(); }); });
})();

/* ---------- Библиотека секций (страница library, только для команды): ярлыки и окно «Настройки», схлопывание отступов ---------- */
(function () {
  'use strict';
  if (!document.querySelector('main > .ann')) return;
  function closeAnnPops(except) {
    document.querySelectorAll('.ann-pop.is-open').forEach(function (p) {
      if (p === except) return;
      p.classList.remove('is-open');
      if (p._btn) p._btn.setAttribute('aria-expanded', 'false');
    });
  }
  function makeBtn(text) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'ann-tag';
    // значок настроек: ярлык не просто подпись, он открывает окно «Настройки»
    b.innerHTML = '<i class="ms" data-i="settings" aria-hidden="true"></i>';
    b.appendChild(document.createTextNode(text));
    b.setAttribute('aria-expanded', 'false');
    return b;
  }
  function bindPop(btn, pop) {
    pop._btn = btn;
    btn.onclick = function (e) {
      e.stopPropagation();
      closeAnnPops(pop);
      var open = pop.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      // окно открывается вверх от ярлыка: если его верх ушёл под шапку или за экран — прокручиваем страницу вверх
      if (open) {
        var hx = document.querySelector('.hx'), top = hx ? hx.offsetHeight : 0; // при прокрутке вверх шапка выезжает — место под неё оставляем всегда
        var d = pop.getBoundingClientRect().top - top - 16;
        if (d < 0) window.scrollBy(0, d);
      }
    };
  }
  // условие проверяется по цепочке: настройка, от которой зависит эта, тоже должна быть видна
  function cfgOn(g, s) {
    if (!s.when) return true;
    var up = g.conf.settings.filter(function (x) { return x.key === s.when[0]; })[0];
    return cfgOn(g, up) && s.when[1].indexOf(g.state[s.when[0]]) >= 0;
  }
  function cfgCode(g) {
    // настройка, скрытая условием, в сочетании всегда со значением по умолчанию (как при сборке)
    return g.conf.settings.map(function (s) { return s.key + '=' + (cfgOn(g, s) ? g.state[s.key] : s.default); }).join('|');
  }
  function segRow(label, options, value, pick) {
    var row = document.createElement('div');
    row.className = 'set-row';
    var l = document.createElement('span');
    l.textContent = label;
    var seg = document.createElement('div');
    seg.className = 'set-seg';
    seg.setAttribute('role', 'group');
    seg.setAttribute('aria-label', label);
    options.forEach(function (o) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = o[1];
      b.className = o[0] === value ? 'is-active' : '';
      b.setAttribute('aria-pressed', o[0] === value ? 'true' : 'false');
      b.onclick = function (e) { e.stopPropagation(); pick(o[0]); };
      seg.appendChild(b);
    });
    row.appendChild(l);
    row.appendChild(seg);
    return row;
  }
  // поля секции: [название, обязательное, [поля группы]] (library/page.py, INFO)
  function fieldList(items) {
    var ul = document.createElement('ul');
    ul.className = 'set-list';
    items.forEach(function (f) {
      var li = document.createElement('li');
      li.appendChild(document.createTextNode(f[0]));
      if (f[1]) {
        var r = document.createElement('span');
        r.className = 'set-req';
        r.textContent = 'обязательное';
        li.appendChild(r);
      }
      if (f[2] && f[2].length) li.appendChild(fieldList(f[2]));
      ul.appendChild(li);
    });
    return ul;
  }
  function infoBlock(title, body) {
    var d = document.createElement('div');
    d.className = 'set-info';
    var h = document.createElement('p');
    h.className = 'set-sub';
    h.textContent = title;
    d.appendChild(h);
    d.appendChild(body);
    return d;
  }
  // окно «Настройки» у каждого сочетания одно и то же: перерисовываем все по общему состоянию группы
  function drawSettings(g) {
    g.els.forEach(function (el) {
      if (!el._set) return;
      var box = document.createElement('div');
      box.className = 'ann-set';
      var h = document.createElement('p');
      h.className = 'set-title';
      h.textContent = g.title;
      box.appendChild(h);
      g.conf.settings.forEach(function (s) {
        if (!cfgOn(g, s)) return;
        box.appendChild(segRow(s.label, s.options, g.state[s.key], function (v) { g.state[s.key] = v; applyCfg(g); }));
      });
      if (g.bg) box.appendChild(segRow('Фон', [['', 'белый'], ['alt', 'серый']], g.alt ? 'alt' : '', function (v) { g.alt = v === 'alt'; applyCfg(g); }));
      var fields = g.conf.fields || [], about = g.conf.about || [];
      if (box.children.length === 1 && !fields.length && !about.length) {
        var none = document.createElement('p');
        none.className = 'set-none';
        none.textContent = 'Настроек нет';
        box.appendChild(none);
      }
      // под настройками: поля секции (обязательные помечены) и особое поведение — справка для команды
      if (fields.length) box.appendChild(infoBlock('Поля', fieldList(fields)));
      if (about.length) {
        var ul = document.createElement('ul');
        ul.className = 'set-list';
        about.forEach(function (t) { var li = document.createElement('li'); li.textContent = t; ul.appendChild(li); });
        box.appendChild(infoBlock('Поведение', ul));
      }
      el._set.pop.replaceChildren(box);
    });
  }
  function applyCfg(g) {
    var code = cfgCode(g), shown = null, wasOpen = g.els.some(function (el) { return el._set && el._set.pop.classList.contains('is-open'); });
    g.els.forEach(function (el) {
      if (el.matches('section.sec')) el.classList.toggle('alt', g.alt);
      if (!el.hasAttribute('data-cfg')) return;
      var on = el.getAttribute('data-cfg') === code;
      el.hidden = !on;
      if (on) shown = el;
    });
    drawSettings(g);
    closeAnnPops();
    // окно остаётся открытым на показанном сочетании
    if (wasOpen && shown && shown._set) { shown._set.pop.classList.add('is-open'); shown._set.btn.setAttribute('aria-expanded', 'true'); }
    joinSections(g.els[0].parentNode);
    window.dispatchEvent(new Event('resize')); // слайдеры в бывших скрытых сочетаниях пересчитывают ширину
  }
  /* Секция собрана во всех сочетаниях настроек (атрибут data-cfg="ключ=значение|…"), видно одно.
     Окно «Настройки» меняет сочетание и фон; настройки описаны в data-settings у пометки .ann (library/page.py, функция opt). */
  function initAnnotations() {
    var anns = document.querySelectorAll('.ann');
    if (!anns.length) return;
    anns.forEach(function (ann) {
      var idEl = ann.querySelector('.id');
      var conf = JSON.parse(ann.getAttribute('data-settings') || '{"settings":[],"bg":false}');
      var g = { els: [], state: {}, conf: conf, alt: false };
      conf.settings.forEach(function (s) { g.state[s.key] = s.default; });
      for (var el = ann.nextElementSibling; el && !el.matches('.ann, .ann-stop'); el = el.nextElementSibling) { // .ann-stop — вариант на демо-странице, не часть секции
        if (!el.classList.contains('grp')) g.els.push(el);
      }
      g.bg = conf.bg && g.els.some(function (el) { return el.matches('section.sec'); });
      ann._grp = g;
      g.title = (idEl ? idEl.textContent + ' ' : '') + ann.querySelector('.ann-box b').textContent;
      // одна кнопка на секцию с названием; окно — название и настройки
      g.els.forEach(function (el) {
        var b = makeBtn(g.title), p = document.createElement('div');
        b.className = 'ann-tag ann-btn';
        p.className = 'ann-pop set';
        bindPop(b, p);
        el._set = { btn: b, pop: p };
        if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
        el.appendChild(b);
        el.appendChild(p);
      });
      drawSettings(g);
    });
    document.documentElement.classList.add('ann-ready');
    document.addEventListener('click', function (e) {
      if (!e.target.closest('.ann-pop')) closeAnnPops();
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAnnPops(); });
  }
  initAnnotations();

  /* ---------- Библиотека секций: схлопывание отступов соседей с одним фоном ----------
     На обычных страницах это делает CSS (селектор соседей). В библиотеке между секциями стоят
     служебные элементы (пометки, подписи вариантов), поэтому класс sec-join ставим здесь. */
  function joinSections(main) {
    var prev = null;
    Array.prototype.forEach.call(main.children, function (el) {
      if (el.matches('.ann')) { prev = null; return; } // полоса-разделитель между секциями: отступы не схлопываем
      if (el.hidden || el.matches('.grp')) return;
      var isSec = el.matches('section.sec');
      el.classList.remove('sec-join');
      var alt = el.classList.contains('alt');
      if (isSec && prev && prev.alt === alt) el.classList.add('sec-join');
      prev = isSec ? { alt: alt } : null; // hero, подменю и прочее разрывают цепочку
    });
  }
  document.querySelectorAll('main').forEach(function (m) {
    if (!m.querySelector(':scope > .ann')) return;
    // в библиотеке фон секций чередуется: белый, серый, белый, серый…
    var n = 0;
    m.querySelectorAll(':scope > .ann').forEach(function (a) {
      var g = a._grp;
      if (!g || !g.bg) return;
      g.alt = n % 2 === 1;
      g.els.forEach(function (el) { if (el.matches('section.sec')) el.classList.toggle('alt', g.alt); });
      drawSettings(g);
      n++;
    });
    joinSections(m);
  });
})();

/* ---------- Калькулятор выплаты («Финансовый защитник»): процент от суммы, но не больше лимита тарифа ---------- */
(function () {
  'use strict';
  document.querySelectorAll('[data-payout]').forEach(function (box) {
    var pct = +box.dataset.payout, input = box.querySelector('input');
    function rub(n) { return String(n).replace(/\B(?=(\d{3})+$)/g, '\u00a0') + '\u00a0₽'; }
    function draw() {
      var base = Math.round(input.value * pct / 100);
      var debt = (input.value === input.max ? 'от ' : '') + rub(+input.value); // правый край — эта сумма и больше
      box.querySelector('output').textContent = debt;
      input.setAttribute('aria-valuetext', debt);
      box.querySelectorAll('[data-limit]').forEach(function (el) {
        var lim = +el.dataset.limit;
        el.querySelector('b').textContent = rub(Math.min(base, lim));
        el.querySelector('small').textContent = base >= lim ? 'Максимум тарифа' : pct + '% ' + box.dataset.of;
      });
    }
    input.addEventListener('input', draw);
    draw();
  });
})();

/* ---------- Шапка: выпадающие окна, окно контактов, мобильное меню, поиск, клавиатура ---------- */
(function () {
  function items(h) { return [].slice.call(h.querySelectorAll('[data-hx]')); }
  function fit(h) {
    var drop = h.querySelector('.hx-drop'), on = drop.querySelector('.hx-pane.is-on');
    if (on) drop.style.height = on.offsetHeight + 'px';
  }
  /* широкое окно (сервисы) — по центру строки, узкое (data-w) — под своим пунктом меню, не выходя за края; не шире строки */
  function place(h, pane, key) {
    var bar = h.querySelector('.hx-bar'), drop = h.querySelector('.hx-drop'), btn = h.querySelector('[data-hx="' + key + '"]');
    var bw = bar.clientWidth, w = Math.min(+pane.getAttribute('data-w') || 1160, bw), left;
    if (pane.getAttribute('data-w')) {
      var r = btn.getBoundingClientRect(), br = bar.getBoundingClientRect();
      left = Math.max(0, Math.min(r.left - br.left - 8, bw - w));
    } else left = (bw - w) / 2;
    pane.style.width = w + 'px';
    drop.style.width = w + 'px';
    drop.style.left = left + 'px';
  }
  function show(h, key) {
    clearTimeout(h._t);
    var prev = h.getAttribute('data-open');
    if (prev === key) return;
    var drop = h.querySelector('.hx-drop'), pane = drop.querySelector('[data-pane="' + key + '"]'), list = items(h);
    var panes = [].slice.call(drop.querySelectorAll('.hx-pane'));
    if (!prev) {
      /* открытие «с нуля»: содержимое, место и высота окна меняются мгновенно, без следов прошлого окна */
      panes.concat(drop).forEach(function (el) { el.style.transition = 'none'; });
      panes.forEach(function (p) { p.classList.remove('is-on', 'from-l', 'from-r'); });
      pane.classList.add('is-on');
      place(h, pane, key);
      fit(h);
      void drop.offsetWidth;
      panes.concat(drop).forEach(function (el) { el.style.transition = ''; });
    } else {
      var dir = list.indexOf(h.querySelector('[data-hx="' + key + '"]')) > list.indexOf(h.querySelector('[data-hx="' + prev + '"]')) ? 1 : -1;
      panes.forEach(function (p) {
        if (p === pane) return;
        var was = p.classList.contains('is-on');
        p.classList.remove('is-on', 'from-l', 'from-r');
        if (was) p.classList.add(dir > 0 ? 'from-l' : 'from-r');
      });
      pane.classList.remove('from-l', 'from-r');
      pane.classList.add(dir > 0 ? 'from-r' : 'from-l'); void pane.offsetWidth; pane.classList.remove('from-l', 'from-r');
      pane.classList.add('is-on');
      place(h, pane, key);
      fit(h);
    }
    list.forEach(function (b) { b.setAttribute('aria-expanded', b.getAttribute('data-hx') === key ? 'true' : 'false'); });
    h.setAttribute('data-open', key);
    h.classList.add('is-open');
    document.documentElement.classList.add('hx-dimmed');
  }
  function hide(h) {
    clearTimeout(h._t);
    if (!h.classList.contains('is-open')) return;
    h.removeAttribute('data-open');
    h.classList.remove('is-open');
    if (!document.querySelector('.hx-cont:not([hidden])')) document.documentElement.classList.remove('hx-dimmed');
    items(h).forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
  }
  document.addEventListener('mouseover', function (e) {
    var h = e.target.closest('.hx');
    if (!h) return;
    clearTimeout(h._t);
    var b = e.target.closest('[data-hx]');
    if (b) show(h, b.getAttribute('data-hx'));
    else if (e.target.closest('.hx-bar .hx-item, .hx-bar .hx-logo, .hx-right')) h._t = setTimeout(function () { hide(h); }, 120);
  });
  document.addEventListener('mouseout', function (e) {
    var h = e.target.closest('.hx');
    if (h && !(e.relatedTarget && h.contains(e.relatedTarget))) h._t = setTimeout(function () { hide(h); }, 200);
  });
  /* окно контактов по клику на телефон */
  function contClose() {
    document.querySelectorAll('.hx-cont:not([hidden])').forEach(function (c) {
      c.hidden = true;
      var b = c.parentNode.querySelector('[data-hx-cont]');
      if (b) b.setAttribute('aria-expanded', 'false');
    });
  }
  document.addEventListener('mouseover', function (e) {
    if (e.target.closest('.hx [data-hx]')) contClose();
  });
  /* мобильное меню (до 959px): окно на весь экран, разделы — аккордеон (details), при открытии все закрыты */
  function menuClose() {
    document.querySelectorAll('.hx-mnav:not([hidden])').forEach(function (m) {
      m.hidden = true;
      var b = m.closest('.hx').querySelector('[data-hx-menu]');
      if (b) { b.setAttribute('aria-expanded', 'false'); b.focus(); }
    });
    document.documentElement.classList.remove('hx-lock');
  }
  window.matchMedia('(min-width:960px)').addEventListener('change', function (e) { if (e.matches) menuClose(); });
  document.addEventListener('click', function (e) {
    var mb = e.target.closest('[data-hx-menu]');
    if (mb) {
      contClose();
      var mn = mb.closest('.hx').querySelector('.hx-mnav');
      mn.querySelectorAll('.hx-acc').forEach(function (d) { d.open = false; });  // при открытии меню все разделы закрыты
      mn.scrollTop = 0;
      mn.hidden = false;
      mb.setAttribute('aria-expanded', 'true');
      document.documentElement.classList.add('hx-lock');
      mn.querySelector('[data-hx-menu-close]').focus();
      return;
    }
    if (e.target.closest('[data-hx-menu-close]')) menuClose();
    else if (e.target.closest('.hx-mnav a')) menuClose();  // переход по ссылке или открытие заявки закрывают меню
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') menuClose(); });
  document.addEventListener('click', function (e) {
    var cb = e.target.closest('[data-hx-cont]');
    if (cb) {
      var c = cb.parentNode.querySelector('.hx-cont'), open = c.hidden;
      contClose();
      document.querySelectorAll('.hx.is-open').forEach(hide);
      if (open) {
        c.hidden = false; cb.setAttribute('aria-expanded', 'true');
        /* затемнение и размытие страницы, как у меню; на телефоне у шторки своё затемнение */
        if (matchMedia('(min-width:768px)').matches) document.documentElement.classList.add('hx-dimmed');
      }
      return;
    }
    if (e.target.closest('[data-hx-cont-close]') || !e.target.closest('.hx-cont')) contClose();
  });
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.hx [data-hx]');
    if (b) { var h = b.closest('.hx'); if (h.getAttribute('data-open') === b.getAttribute('data-hx')) hide(h); else show(h, b.getAttribute('data-hx')); return; }
    if (e.target.closest('.hx-dim')) { document.querySelectorAll('.hx.is-open').forEach(hide); document.documentElement.classList.remove('hx-dimmed'); return; }
    var s = document.querySelector('.hx-search');
    if (!s) return;
    if (e.target.closest('[data-hx-search]')) {
      document.querySelectorAll('.hx.is-open').forEach(hide);
      s._from = e.target.closest('[data-hx-search]');
      s.hidden = false; s.querySelector('input').focus(); return;
    }
    if (!s.hidden && (e.target === s || e.target.closest('[data-hx-close]'))) s.hidden = true;
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    /* Esc закрывает всё и возвращает фокус на кнопку, которая открыла окно */
    var back = null, oc = document.querySelector('.hx-cont:not([hidden])'), s = document.querySelector('.hx-search');
    if (oc) back = oc.parentNode.querySelector('[data-hx-cont]');
    document.querySelectorAll('.hx.is-open').forEach(function (h) {
      if (h.contains(document.activeElement)) back = h.querySelector('[data-hx="' + h.getAttribute('data-open') + '"]');
    });
    if (s && !s.hidden) back = s._from;
    contClose();
    document.querySelectorAll('.hx.is-open').forEach(hide);
    if (s) s.hidden = true;
    if (back) back.focus();
  });
  /* клавиатура: стрелка вниз на пункте открывает окно и переводит фокус на первую ссылку; стрелки ходят по ссылкам окна,
     вверх с первой — назад на пункт; фокус на другом пункте меню переключает окно, фокус вне шапки — закрывает */
  function links(h) { return [].slice.call(h.querySelectorAll('.hx-pane.is-on a')); }
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
    var h = e.target.closest('.hx');
    if (!h) return;
    var b = e.target.closest('.hx-pill [data-hx]');
    if (b && e.key === 'ArrowDown') {
      e.preventDefault();
      show(h, b.getAttribute('data-hx'));
      setTimeout(function () { var l = links(h); if (l[0]) l[0].focus(); }, 30);  // окно становится видимым не сразу
      return;
    }
    if (!e.target.closest('.hx-drop')) return;
    e.preventDefault();
    var list = links(h), i = list.indexOf(e.target);
    if (e.key === 'ArrowDown' && i < list.length - 1) list[i + 1].focus();
    else if (e.key === 'ArrowUp') {
      if (i > 0) list[i - 1].focus();
      else h.querySelector('[data-hx="' + h.getAttribute('data-open') + '"]').focus();
    }
  });
  document.addEventListener('focusin', function (e) {
    var h = e.target.closest('.hx');
    document.querySelectorAll('.hx.is-open').forEach(function (x) { if (x !== h) hide(x); });
    if (!h || !h.classList.contains('is-open') || e.target.closest('.hx-drop')) return;
    var b = e.target.closest('.hx-pill [data-hx]');
    if (b) show(h, b.getAttribute('data-hx')); else hide(h);
  });
})();

/* ---------- Шапка при прокрутке ----------
   У верха страницы шапка уезжает вместе со страницей и не меняет вид. Когда она целиком за краем экрана (y > её высоты),
   становится компактной (is-stuck) без анимации — этого не видно. Прокрутка вверх на UP px подряд — выезжает (is-shown), вниз — уезжает обратно
   (пока открыто её окно или меню — остаётся). У самого верха (y <= 4) снова полная.
   html.hx-pinned — шапка выехала и видна: подменю страницы встаёт под неё (--hdr-vis) */
(function () {
  var UP = 400;                                     // столько надо прокрутить вверх, чтобы шапка выехала
  var last = window.scrollY, prev = last, peak = last;  // peak — где началась прокрутка вверх
  function busy(h) {
    return h.classList.contains('is-open') || h.querySelector('.hx-cont:not([hidden]), .hx-mnav:not([hidden])') || h.contains(document.activeElement) && document.activeElement !== document.body;
  }
  function onScroll(show) {
    var y = window.scrollY, d = y - last;
    if (y > prev) peak = y;
    prev = y;
    document.querySelectorAll('.hx').forEach(function (h) {
      // высота полной шапки в px: у компактной недостающее добирает margin-bottom (--hdr-h читать нельзя: там «6rem», а не px)
      var H = h.offsetHeight + (parseFloat(getComputedStyle(h).marginBottom) || 0);
      var was = h.classList.contains('is-shown'), shown = was;
      if (y <= 4) shown = false;
      else if (show === true || peak - y >= UP && y > H) shown = true;  // вверх на UP px (или фокус с клавиатуры) — выезжает
      else if (d > 4 && y > H && !busy(h)) shown = false;                // вниз за пределами верхней части — уезжает
      h.classList.toggle('is-shown', shown);
      var stuck = shown || y > H;
      if (stuck !== h.classList.contains('is-stuck')) {
        // спрятанная шапка меняет вид за краем экрана — сразу, без анимации; видимая (у самого верха) — плавно
        var quiet = !was && !shown;
        if (quiet) h.classList.add('is-quiet');
        h.classList.toggle('is-stuck', stuck);
        if (quiet) { void h.offsetHeight; h.classList.remove('is-quiet'); }
      }
      document.documentElement.classList.toggle('hx-pinned', shown);
    });
    if (Math.abs(d) > 4) last = y;
  }
  window.addEventListener('scroll', function () { onScroll(); }, { passive: true });
  /* фокус с клавиатуры на спрятанной шапке — показать её */
  document.addEventListener('focusin', function (e) { if (e.target.closest('.hx')) onScroll(true); });
  onScroll();
})();

/* ---------- Шапка: пункты меню уходят в «Ещё» по одному, когда строке не хватает ширины; если не хватает и тогда,
   у кнопки телефона номер сменяется иконкой (no-num). Порядок один и тот же при любой ширине, поэтому номер,
   скрытый на какой-то ширине, скрыт и на всех более узких (без «то есть, то нет»).
   До 959px (капсулы нет) номера нет всегда, так же скрывается «Оставить заявку» — она остаётся в меню ---------- */
(function () {
  var ORDER = ['promo', 'company', 'partners', 'clients'];  // кто уходит первым
  function el(h, k) { return h.querySelector('.hx-pill [data-hx="' + k + '"], .hx-pill [data-k="' + k + '"]'); }
  function fitMore(h) {
    var bar = h.querySelector('.hx-bar'), pill = h.querySelector('.hx-pill');
    ORDER.forEach(function (k) { el(h, k).classList.remove('is-out'); });
    h.classList.remove('has-more', 'no-lead', 'no-num');
    var out = [];
    var cs = getComputedStyle(bar), gap = parseFloat(cs.columnGap) || 0;
    var avail = bar.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    var right = h.querySelector('.hx-right'), mob = getComputedStyle(pill).display === 'none';
    // логотип считаем в полном размере (48px, до 959px — 44px), даже если шапка сейчас прилипшая и он меньше:
    // иначе при прокрутке к верху страницы номер или пункты не помещались бы
    var img = h.querySelector('.hx-logo img'), rem = parseFloat(getComputedStyle(document.documentElement).fontSize);
    var logoW = img && img.offsetHeight ? img.offsetWidth * (mob ? 2.75 : 3) * rem / img.offsetHeight : h.querySelector('.hx-logo').offsetWidth;
    if (mob) {
      if (logoW + gap + right.scrollWidth > avail) h.classList.add('no-lead');
    } else {
      var need = function () {
        return logoW + right.offsetWidth + pill.offsetWidth + 2 * gap;
      };
      for (var i = 0; i < ORDER.length && need() > avail; i++) {
        h.classList.add('has-more');
        el(h, ORDER[i]).classList.add('is-out');
        out.push(ORDER[i]);
      }
      if (need() > avail) h.classList.add('no-num');
    }
    h.querySelectorAll('.hx-more-sec').forEach(function (s) { s.hidden = out.indexOf(s.getAttribute('data-sec')) < 0; });
  }
  function all() { document.querySelectorAll('.hx').forEach(fitMore); }
  // сразу, без задержки: подгонка дешёвая, а с задержкой шапка на миг вылезала за край при повороте экрана
  window.addEventListener('resize', all);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(all);
  all();
})();

/* ---------- Пагинация (по гайду Контура): номера, «Дальше», Ctrl + ← / → (на Mac ⌥), стрелки двигают фокус по номерам ----------
   Какие номера показывать, считает только сборка (pager_items в blocks.py): в data-items раскладка для каждой выбранной страницы,
   через «|», многоточие — «-». Скрипт своего расчёта не делает, только перерисовывает. На сайте номера рисует сервер. */
(function () {
  'use strict';
  function ico(n) { return '<i class="ms" data-i="' + n + '" aria-hidden="true"></i>'; }
  function render(nav, cur) {
    var total = +nav.dataset.total;
    nav.dataset.cur = cur;
    var keys = '<span class="pg-keys" aria-hidden="true">' + (cur > 1 ? ico('arrow_back') : '') + 'Ctrl' + (cur < total ? ico('arrow_forward') : '') + '</span>';
    nav.querySelector('ul').innerHTML = nav.dataset.items.split('|')[cur - 1].split(' ').map(function (p) {
      if (p === '-') return '<li class="pg-gap" aria-hidden="true">…</li>';
      if (+p === cur) return '<li><span class="pg-cur" aria-current="page">' + p + '</span>' + keys + '</li>';
      return '<li><a class="pg-num" href="#" data-page="' + p + '">' + p + '</a></li>';
    }).join('');
    var nx = nav.querySelector('.pg-next');
    nx.outerHTML = cur < total ? '<a class="pg-next" href="#" data-page="' + (cur + 1) + '">Дальше' + ico('chevron_right') + '</a>'
                               : '<span class="pg-next is-off">Дальше' + ico('chevron_right') + '</span>';
  }
  function go(nav, cur) {
    var total = +nav.dataset.total;
    cur = Math.max(1, Math.min(total, cur));
    if (cur === +nav.dataset.cur) return;
    render(nav, cur);
    /* демо: карточки не меняются, страница возвращается к началу списка */
    var sec = nav.closest('section');
    if (sec) sec.scrollIntoView({ behavior: 'smooth' });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('.pager [data-page]');
    if (!a) return;
    e.preventDefault();
    go(a.closest('.pager'), +a.dataset.page);
  });
  document.addEventListener('keydown', function (e) {
    var mac = /Mac/.test(navigator.platform), mod = mac ? e.altKey : e.ctrlKey;
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
    var t = e.target;
    if (mod) { /* на странице одна видимая пагинация (на «Акциях» — на открытой вкладке) */
      if (t.closest && t.closest('input,textarea,select,[contenteditable]')) return;
      var nav = Array.prototype.filter.call(document.querySelectorAll('.pager'), function (n) { return n.offsetParent; })[0];
      if (!nav) return;
      e.preventDefault();
      go(nav, +nav.dataset.cur + (e.key === 'ArrowRight' ? 1 : -1));
      return;
    }
    if (!t.closest || !t.closest('.pager')) return;
    var links = Array.prototype.slice.call(t.closest('.pager').querySelectorAll('.pg-num,.pg-cur'));
    var i = links.indexOf(t.closest('.pg-num,.pg-cur'));
    if (i < 0) return;
    e.preventDefault();
    var n = links[Math.max(0, Math.min(links.length - 1, i + (e.key === 'ArrowRight' ? 1 : -1)))];
    if (n.classList.contains('pg-cur')) n.tabIndex = -1;
    n.focus();
  });
})();

/* ---------- Статья: «Содержание» подсвечивает раздел, который сейчас читают ---------- */
(function () {
  'use strict';
  var toc = document.querySelector('.art-toc');
  if (!toc) return;
  var links = Array.prototype.slice.call(toc.querySelectorAll('a'));
  var heads = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
  function mark() {
    var line = window.innerHeight * 0.3, on = 0;
    heads.forEach(function (h, i) { if (h && h.getBoundingClientRect().top <= line) on = i; });
    links.forEach(function (a, i) { a.classList.toggle('is-on', i === on); });
  }
  window.addEventListener('scroll', mark, { passive: true });
  mark();
})();
