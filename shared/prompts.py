# -*- coding: utf-8 -*-
"""Промпты картинок главной, раунд 5 (2026-12-23): на английском, до 10 предложений (служебное; когда картинка готова, строку убрать).
Ключ — имя файла в img/ (webp). Ч/б — только у трёх направлений: там картинка в паре с фирменным цветом и паттерном, остальное цветное.
Люди только в hero и «Для жизни», внешность славянская. Акции — как новости: ч/б вырезка на узоре из генератора, бирюзовая только одна деталь — сама выгода."""

_OBJ = (' High-contrast black-and-white studio photograph with deep blacks, clean whites and hard side light, no color tint.'
        ' PNG with a transparent background, no floor and no cast shadow, aspect ratio 3:2, at least 1800 × 1200 px.'
        ' No text, logos, frames, patterns or graphic elements.')

_3D = (' One simple solid shape with large flat faces and softly beveled edges, readable at a glance even at 100 px.'
       ' Material: satin holographic foil over frosted glass, with smooth iridescent color shifts between turquoise #3FFFF3, blue #3900DB, white and a touch of warm pink.'
       ' Bright, airy and light-toned overall, so that it stands out on both a deep blue and a dark navy card.'
       ' Three-quarter view from slightly above, one object centered and filling 80 percent of the frame.'
       ' Soft diffused studio light, no neon edges, no dark glass, no crystals, no video game look.'
       ' PNG with a transparent background and no shadow, square 1:1, at least 1600 × 1600 px.'
       ' No text, letters, logos, people or extra parts.')

# Новости (2026-12-24, стиль выбран пользователем): ч/б вырезка с фирменной графикой. Magnific, модель Google Nano Banana 3, 3:2, 2k, образец приёма — news3.
# Цвет фона и композиция у каждой новости свои. Фон на 5 единиц L* светлее или темнее фирменного, чтобы не сливался с фоном секции:
# синий #4A1AF0, тёмно-синий #172A52, серый #DEDEDE (у news3 синий сдвинут после генерации).
# Узоры у news1 и news2 собраны кодом из паттернов брендбука (brand/news-art/compose.py): полосы из промпта заменены. Новым картинкам заказывать только вырезку на ровном фоне.
# «Новости»: узор из генератора (/_check/pattern.html, файлы brand/news-art/pattern-news1–3) отдаём нейросети образцом, она дорисовывает предмет
_NEWS = ('Edit the reference image: keep its flat geometric pattern exactly as it is, same shapes, scale, angles, positions and flat colors, edge to edge, and add one object on top of it.'
         ' The object is a precise high-contrast black-and-white photographic cut-out with hard side light and a fine halftone print grain, no color in it, crisp edges, only a small hard flat shadow. ')
_NEWS_END = (' Serious editorial photo-collage for a business magazine, strict, confident, adult, not a cartoon, one clear idea, readable when small.'
             ' Aspect ratio 3:2, no gradients, glow, frame, text, letters, numbers or logos.')

PROMPTS = {
    # v8 (2026-12-24): Google Nano Banana 3, 16:9, 2k; образцы — зеркально отражённая img/hero-v7.webp и фирменная стрелка (--arr). v9: Magnific One, образцы — v8 и стрелка, просьба переснять как неретушированное документальное фото: живая кожа, обычные пропорции лица, без сглаживания (не выбран). v10: Seedream 5.5 с той же просьбой, затем замена телефона на iPhone 17 Pro.
    # v11: Seedream 5.5, сюжет «проколотое колесо», крупно, на уровне колеса; отъезд камеры и стрелка — заготовкой в коде, доводка — Nano Banana 3 (теперь roadside/img/hero-v1.webp).
    # v12–v14: Seedream 5.5 убрал машину и дорисовал фигуру, фон вырезан, узор — из генератора .claude/tools/pattern.js: steps 2078 gray/nw, steps 1924 aqua/tn, zig 1308 navy/ta.
    # v15 (на сайте): ч/б город — Seedream 5.5 убрал с v10 девушку и машину; сверху та же вырезка со сдвигом 150 px от исходного места
    'hero': 'Recreate the scene of the first image as a new wide 16:9 photograph with selective color. The same young woman: same face, hair, laughing smile and deep blue phone at her ear.'
            ' She is seen from behind in a three-quarter view and looks up to the left, her face in profile. She leans on the roof of the car, which enters from the bottom left corner.'
            ' Her whole head with hair sits between 52 and 80 percent of the width and between 8 and 42 percent of the height.'
            ' The upper left 40 percent contains only background, because the site covers it with a diagonal shape.'
            ' Oversized deep blue #3900DB hoodie with one large white brand arrow on the back: reproduce the geometry of the second image exactly, not mirrored, pointing up and to the right, following the folds of the fabric.'
            ' Only the woman (skin, hair, hoodie, phone) stays in natural full color. The sky, buildings, car and reflections are pure neutral high-contrast black and white, no blue tint.'
            ' Low camera angle, bright sunny daylight, light modernist buildings, candid fashion campaign mood. No text, logos, license plates, frames or diagonal shapes.',
    # realty-v9, auto-v9, life-v8 (2026-12-25, на сайте): Grok Imagine 2.0, 3:2, без образца, промпты по тем же описаниям, что ниже, на ровном светло-сером фоне; фон вырезан в Magnific,
    # сдвиг и ч/б — brand/directions-art/compose.py. Seedream 5.5 (v8, v8, v7) отклонён: бытовые кадры
    'realty': 'The corner of a modern light concrete apartment building seen from the street, with a calm grid of deep balconies and dark windows.'
              ' Strong two-point perspective: the front corner edge is strictly vertical and stands at 75 percent of the width, and both roof lines run down from it.'
              ' The left roof line goes from the top of that edge down to the bottom of the frame at 20 percent of the width, like one clean diagonal.'
              ' The top of the building is 5 percent below the upper edge, and the building runs out of the right and bottom edges.'
              ' Large simple shapes only: no plants, furniture, people, wires or small details.'
              ' The area to the left of the diagonal is fully transparent.' + _OBJ,
    'auto': 'The front left part of a modern sleek sedan with no recognizable brand, light silver body, cropped close and seen at headlight level.'
            ' The windshield, the side mirror, one long sharp headlight and the front wheel are visible, and the car runs out of the right and bottom edges.'
            ' The roof line starts at 16 percent of the height, the mirror is at 48 percent of the width, and the wheel touches the bottom edge at 45 percent of the width.'
            ' The left 38 percent of the frame is fully transparent.'
            ' Long smooth reflections, bright rim light along the roof, mirror and wheel arch, so that the outline reads on a dark navy card.' + _OBJ,
    'life': 'Portrait of a confident Slavic woman lawyer of about 32 with light brown hair in a loose low bun, light eyes, natural skin and thin black-rimmed glasses.'
            ' She looks to the side and up to the right, her head in a three-quarter profile, with a calm hint of a smile.'
            ' She wears a dark tailored blazer and one small hoop earring.'
            ' Her head is between 5 and 65 percent of the height and between 37 and 85 percent of the width, and her shoulders run out of the bottom and right edges.'
            ' The area to the left of her is fully transparent, with clean fine hair edges.' + _OBJ,
    'offer1': _NEWS + 'Object: the hand of a building inspector in a dark work jacket sleeve holding a professional pistol-grip thermal imaging camera, body mid gray, extreme close-up: the screen faces the viewer straight on, about 50 percent of the frame width and 55 percent of the height, slightly right of center; the grip and the hand are cropped by the bottom edge. On the screen a black-and-white room corner with one large window and one large crisp turquoise #3FFFF3 patch of a hidden heat leak with a stepped edge, about one third of the screen, no text or icons. The turquoise detail is the only accent. The top left corner shows only the pattern.' + _NEWS_END,
    'offer2': _NEWS + 'Object: two identical large chrome steel adjustable wrenches side by side, parallel, tilted 20 degrees to the right, jaws up, about 110 percent of the frame height, handles cropped by the bottom edge, slightly right of center. The left one is plain, the right one is a gift: a wide flat turquoise #3FFFF3 satin ribbon tied around its handle in a large neat bow. No hands, gift boxes or confetti. The turquoise detail is the only accent. The top left corner shows only the pattern.' + _NEWS_END,
    'offer3': _NEWS + 'Object: an adult hand in a dark suit sleeve and white cuff, coming from the right edge, holding a steel ring with two large modern door keys and one large blank price tag in flat turquoise #3FFFF3, as large as the keys, facing the viewer, in the center of the frame, together about 65 percent of the frame height. No house-shaped keychain, no percent signs. The turquoise detail is the only accent. The top left corner shows only the pattern.' + _NEWS_END,
    'partner1': '3D icon: one thick upright certificate sheet with a single folded corner and a large check mark cut through it.' + _3D,
    'partner2': '3D icon: one thick hexagonal nut standing upright, with a clean round hole in the center.' + _3D,
    'news1': _NEWS + 'Object: a dramatic extreme close-up of one car wheel, a studded winter tire on a modern multi-spoke alloy rim. The wheel is larger than the frame: center at 88 percent of the width and 58 percent of the height, diameter about 150 percent of the frame height, so only its left half is visible in the right 60 percent, boldly cropped by the right, top and bottom edges. Seen almost from the side, turned slightly to the viewer: sidewall, spokes and a strip of chunky tread with studs. The left 40 percent shows only the pattern. No car body, no snowflakes.' + _NEWS_END,
    'news2': _NEWS + 'Object: one straight highway with traffic, exactly top-down view, at 45 degrees from the bottom left to the top right corner, about 45 percent of the frame height wide, the pattern visible on both sides. Dark asphalt, white lane lines, four lanes, right-hand traffic. The hero in the center, driving toward the top right: a large white flatbed tow truck carrying one car; around it four or five ordinary gray cars, each inside its lane, at the same scale. No interchange, trees, map or pins.' + _NEWS_END,
    'news3': _NEWS + 'The bands are the sound of a ringing phone: they fan out from it to the left edge. Object: an adult hand in a dark jacket cuff holding a smartphone upright over the line where the bands bend, at about 62 percent of the width; on the black screen only an empty light gray faceless silhouette and two plain round buttons. No mask, no thief.' + _NEWS_END,
}
