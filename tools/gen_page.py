import sys,os
S=int(os.environ.get('STAGE','8'))
if S>=4:
    FOCUS="focus-ring"
    PRIMARY="btn-primary"
    LIGHT="btn-light"
    OUTLINE_L="btn-outline-light"
    OUTLINE="btn-outline"
    CONT="mx-auto w-full max-w-container px-4 md:px-6 lg:px-8"
    SEC="py-12 md:py-16 lg:py-20"
    EYE="eyebrow"
    H2="h2"
    CARD="card"
    NAVL="nav-link"
    FIELD="field"
    FL="footer-link"
else:
    FOCUS="focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold"
    BTN="inline-flex min-h-11 items-center justify-center rounded-lg px-6 py-3 text-center text-base font-semibold transition duration-200 active:scale-95 disabled:cursor-not-allowed disabled:opacity-50 "+FOCUS
    PRIMARY=BTN+" bg-wine text-white hover:bg-wine-dark"
    LIGHT=BTN+" bg-cream text-wine hover:bg-linen"
    OUTLINE_L=BTN+" border border-cream text-cream hover:bg-cream/10"
    OUTLINE=BTN+" border border-wine text-wine hover:bg-wine/10"
    CONT="mx-auto w-full max-w-container px-4 md:px-6 lg:px-8"
    SEC="py-12 md:py-16 lg:py-20"
    EYE="mb-2 text-sm font-semibold uppercase tracking-widest text-wine"
    H2="font-display text-3xl font-bold leading-tight text-ink md:text-4xl"
    CARD="rounded-2xl border border-rule bg-surface p-6 shadow-ambient"
    NAVL="flex min-h-11 items-center text-base font-medium text-ink hover:text-wine "+FOCUS
    FIELD="w-full min-h-11 rounded-lg border border-line bg-surface px-3 py-2 text-base text-ink "+FOCUS
    FL="inline-flex min-h-11 items-center text-stone-200 transition-colors hover:text-white hover:underline "+FOCUS
def heading(eyebrow,title,id_):
    return f'''<header class="mb-8 max-w-2xl md:mb-10">
          <p class="{EYE}">{eyebrow}</p>
          <h2 id="{id_}" class="{H2}">{title}</h2>
        </header>'''
cards=[
 ("wardrobe","Гардероб","Цифрова шафа","Фото речей, автоматичне вирізання фону та впорядковані категорії.","Зображення речей у цифровому гардеробі",[("Автовидалення фону","3–5 с"),("Категорії та сезони","у фільтрах"),("Додавання з камери або галереї","1 крок")]),
 ("lookbuilder","Look Builder","Образи","Перетягуй речі на полотно й збирай образ без перезавантаження сторінки.","Полотно Look Builder з речами образу",[("Відгук віджета","&lt; 300 мс"),("Перетягування речей","на полотні"),("Збереження образу","1 клік")]),
 ("pricealert","Price-alerts","Знижки","Додай посилання та розмір — Vesti повідомить, щойно ціна знизиться.","Сповіщення про зниження ціни",[("Поріг сповіщення","−5%"),("Розмір речі","враховується"),("Посилання на товар","у картці речі")]),
 ("capsules","Капсули","Готові ідеї","Добірки речей, які легко поєднуються: Smart Casual, Office та вечірній стиль.","Добірки капсульного гардероба",[("Smart Casual","12 речей"),("Office","10 речей"),("Вечірній","8 речей")]),
 ("laundry","Стан речей","Порядок","Позначай, що в пранні, — такі речі не потраплять до образу.","Річ у пранні позначена в гардеробі",[("Статус «у пранні»","блокує додавання"),("Повернення в шафу","1 клік"),("Підказка на полотні","role=status")]),
 ("planner","Планер тижня","Планування","Збери образи на весь тиждень і не думай про вибір вранці.","Планер образів на тиждень",[("Образів на тиждень","до 7"),("Копіювання образу","на інший день"),("Нагадування","ввечері")]),
]
def card(c):
    n,title,eye,desc,alt,items=c
    lis="".join(f'''
              <li class="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1 border-t border-rule py-2.5 text-sm">
                <span class="min-w-0 flex-1 leading-relaxed text-ink">{a}</span>
                <strong class="font-semibold text-wine">{b}</strong>
              </li>''' for a,b in items)
    return f'''
          <article class="group flex flex-col overflow-hidden rounded-2xl border border-rule bg-surface shadow-ambient transition duration-300 hover:-translate-y-1 hover:shadow-xl motion-reduce:transform-none motion-reduce:transition-none">
            <img class="aspect-[3/2] w-full object-cover" src="assets/images/card-{n}.svg" alt="{alt}" width="600" height="400" loading="lazy">
            <div class="flex flex-1 flex-col p-6">
              <p class="mb-2 text-xs font-semibold uppercase tracking-widest text-muted">{eye}</p>
              <h3 class="mb-2 font-display text-2xl font-semibold text-ink">{title}</h3>
              <p class="mb-4 text-base leading-relaxed text-muted">{desc}</p>
              <details class="mt-auto">
                <summary class="flex min-h-11 cursor-pointer items-center justify-between gap-3 border-t border-rule text-base font-semibold text-wine transition-colors hover:text-wine-dark {FOCUS}">
                  Детальніше
                  <span class="chevron inline-flex h-6 w-6 shrink-0 items-center justify-center rounded-full border border-line text-lg leading-none transition-transform duration-200" aria-hidden="true">+</span>
                </summary>
                <ul class="mt-2">{lis}
                </ul>
                <a class="mt-3 inline-flex min-h-11 items-center text-sm font-semibold text-wine underline underline-offset-4 hover:text-wine-dark {FOCUS}" href="#look-builder">Спробувати в Look Builder</a>
              </details>
            </div>
          </article>'''
six="".join(card(c) for c in cards)
feat=[("wardrobe","Фон зникає сам","Сфотографуй річ — Vesti автоматично вирізає фон за 3–5 секунд. Без ручного обрізання."),("lookbuilder","Look Builder","Перетягуй речі на полотно та збирай образ миттєво — без перезавантаження сторінки."),("pricealert","Розумні price-alerts","Додай посилання та свій розмір — отримаєш сповіщення, щойно ціна знизиться.")]
featcards="".join(f'''
          <article class="{CARD}">
            <img class="mb-4 h-8 w-8" src="assets/icons/{i}.svg" alt="" width="32" height="32">
            <h3 class="mb-2 font-display text-xl font-semibold text-ink">{t}</h3>
            <p class="text-base leading-relaxed text-muted">{d}</p>
          </article>''' for i,t,d in feat)
caps=[("Smart Casual","Базові речі, які легко поєднати між собою на будь-який день тижня.","12 речей · Осінь","bg-wine"),("Office","Стримані силуети для роботи та навчання: піджак, сорочка, класичні штани.","10 речей · Всесезон","bg-wine-deep"),("Вечірній","Акцентні речі для вечора: шовк, оксамит і мінімум аксесуарів.","8 речей · Зима","bg-ink")]
capcards="".join(f'''
          <article class="overflow-hidden rounded-2xl border border-rule bg-surface shadow-ambient">
            <div class="h-28 {c} md:h-32" aria-hidden="true"></div>
            <div class="p-6">
              <h3 class="mb-2 font-display text-xl font-semibold text-ink">{t}</h3>
              <p class="mb-3 text-base leading-relaxed text-muted">{d}</p>
              <p class="text-sm font-semibold text-wine">{m}</p>
            </div>
          </article>''' for t,d,m,c in caps)
revs=[("Нарешті бачу, що в мене чисте, а що в пранні. Ранок без хаосу перед шафою!","Олена, 24 · студентка, Львів"),("Price-alert спрацював на кросівки мого розміру — заощадила 1 200 грн.","Ірина, 31 · маркетологиня, Київ"),("Look Builder — як гра: за хвилину зібрала образи на весь тиждень.","Софія, 19 · студентка, Одеса")]
revcards="".join(f'''
          <figure class="{CARD}">
            <blockquote><p class="mb-4 font-display text-lg italic leading-relaxed text-ink">{q}</p></blockquote>
            <figcaption class="text-sm text-muted">{a}</figcaption>
          </figure>''' for q,a in revs)
chips="".join(f'<li><button class="inline-flex min-h-11 items-center rounded-full border px-4 text-sm font-semibold transition duration-200 {("border-wine bg-wine text-white" if i==0 else "border-line bg-surface text-ink hover:bg-linen")} {FOCUS}" type="button" aria-pressed="{"true" if i==0 else "false"}">{t}</button></li>' for i,t in enumerate(["Усі","Верх","Низ","Взуття"]))
items="".join(f'<li class="flex flex-col rounded-lg border border-rule bg-cream p-3"><span class="text-sm font-semibold text-ink">{a}</span><span class="text-xs text-muted">{b}</span></li>' for a,b in [("Светр оверсайз","Верх · Осінь"),("Джинси mom","Низ · Всесезон"),("Тренч","Верхній одяг"),("Лофери","Взуття · Осінь")])
steps="".join(f'''
          <li class="{CARD}"><span class="mb-3 inline-flex h-10 w-10 items-center justify-center rounded-full bg-wine font-semibold text-white" aria-hidden="true">{n}</span><h3 class="mb-1 font-display text-xl font-semibold text-ink">{t}</h3><p class="text-base text-muted">{d}</p></li>''' for n,t,d in [(1,"Сфотографуй річ","Додай фото з камери або галереї."),(2,"Фон зникне сам","Автовидалення фону за кілька секунд."),(3,"Комбінуй у віджеті","Збери образ у Look Builder і збережи.")])
def field(i,l,tag):
    ctl=f'<textarea id="{i}" name="{i}" rows="4" required class="{FIELD}"></textarea>' if tag=="t" else f'<input id="{i}" name="{i}" type="{tag}" required class="{FIELD}">'
    return f'''
          <div class="flex flex-col gap-1.5"><label for="{i}" class="text-sm font-semibold text-ink">{l}</label>{ctl}</div>'''
MEDIA_REAL=f'''    <!-- MEDIA START: YouTube iframe. aspect-video + w-full зберігають 16:9 на всіх екранах;
         title описує вміст; loading="lazy" + data-src (app.js) відкладають завантаження до наближення секції. -->
    <section class="bg-linen/50 {SEC}" id="media" aria-labelledby="media-title">
      <div class="{CONT}">
        {heading("Натхнення","Капсульний гардероб: з чого почати","media-title")}
        <div class="overflow-hidden rounded-2xl border border-rule bg-ink shadow-ambient">
          <iframe id="care-video" class="aspect-video w-full border-0" data-src="https://www.youtube-nocookie.com/embed/qSIj9YBlaD0?rel=0" title="Як зібрати капсульний гардероб — відео Mademoiselle" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
        </div>
        <p class="mt-4 max-w-3xl text-sm leading-relaxed text-muted">
          Джерело: Mademoiselle, «How to Build a Capsule Wardrobe». Це сторонній тематичний матеріал, а не відео Vesti.
          <a class="{FOCUS} inline-flex min-h-11 items-center font-semibold text-wine underline underline-offset-4 hover:text-wine-dark" href="https://www.youtube.com/watch?v=qSIj9YBlaD0" target="_blank" rel="noopener noreferrer">Дивитися на YouTube ↗</a>
        </p>
      </div>
    </section>
    <!-- MEDIA END: YouTube iframe. -->

'''
VISIT_REAL=f'''    <section class="bg-linen/50 {SEC}" id="visit" aria-labelledby="visit-title">
      <div class="{CONT}">
        {heading("Контакти","Де нас знайти","visit-title")}
        <div class="grid grid-cols-1 items-start gap-8 lg:grid-cols-3">
          <div class="min-w-0 lg:col-span-2">
            <address class="mb-4 not-italic text-base leading-relaxed text-muted">НУ «Львівська політехніка», вул. Степана Бандери, 12, Львів — тут створено навчальний проєкт Vesti.</address>
            <!-- MEDIA START: Google Maps iframe. w-full і h-80 md:h-96 не виходять за межі контейнера;
                 title називає карту, loading="lazy" + data-src відкладають завантаження до наближення секції. -->
            <iframe id="campus-map" class="h-80 w-full rounded-2xl border-0 bg-linen shadow-ambient md:h-96" data-src="https://www.google.com/maps?q=%D0%9D%D0%B0%D1%86%D1%96%D0%BE%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D0%B8%D0%B9+%D1%83%D0%BD%D1%96%D0%B2%D0%B5%D1%80%D1%81%D0%B8%D1%82%D0%B5%D1%82+%D0%9B%D1%8C%D0%B2%D1%96%D0%B2%D1%81%D1%8C%D0%BA%D0%B0+%D0%BF%D0%BE%D0%BB%D1%96%D1%82%D0%B5%D1%85%D0%BD%D1%96%D0%BA%D0%B0&amp;hl=uk&amp;z=16&amp;output=embed" title="Карта Google: НУ «Львівська політехніка», Львів, вул. Степана Бандери, 12" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
            <!-- MEDIA END: Google Maps iframe; нижче резервне посилання. -->
            <a class="{FOCUS} mt-4 inline-flex min-h-11 items-center font-semibold text-wine underline underline-offset-4 hover:text-wine-dark" href="https://www.google.com/maps/search/?api=1&amp;query=%D0%9B%D1%8C%D0%B2%D1%96%D0%B2%D1%81%D1%8C%D0%BA%D0%B0+%D0%BF%D0%BE%D0%BB%D1%96%D1%82%D0%B5%D1%85%D0%BD%D1%96%D0%BA%D0%B0+%D0%A1%D1%82%D0%B5%D0%BF%D0%B0%D0%BD%D0%B0+%D0%91%D0%B0%D0%BD%D0%B4%D0%B5%D1%80%D0%B8+12" target="_blank" rel="noopener noreferrer">Відкрити на Google Картах ↗</a>
          </div>
          <aside class="{CARD} min-w-0" aria-labelledby="weather-title">
            <h3 id="weather-title" class="mb-2 font-display text-2xl font-semibold text-ink">Погода у Львові</h3>
            <p class="mb-4 text-sm leading-relaxed text-muted">Загляньте в прогноз, щоб підібрати образ на день у Look Builder.</p>
            <!-- MEDIA START: WeatherWidget.io. Погода для Львова без запиту геолокації; скрипт підвантажує app.js
                 асинхронно біля цієї секції. Якщо віджет недоступний, лишається посилання на прогноз. -->
            <a class="weatherwidget-io {FOCUS} block min-h-11 break-words rounded-lg bg-cream p-3 text-center font-semibold text-wine underline" href="https://forecast7.com/uk/49d8424d03/lviv/" data-label_1="ЛЬВІВ" data-label_2="ПОГОДА" data-font="Inter" data-mode="Current" data-days="3" data-theme="original" data-basecolor="#f7f1e8" data-textcolor="#2b1b1f" data-highcolor="#6b1e2e" data-lowcolor="#6b5a5e" data-suncolor="#c9a46a" data-cloudcolor="#6b5a5e">Прогноз погоди у Львові ↗</a>
            <!-- MEDIA END: WeatherWidget.io. -->
            <p class="mt-4 text-xs leading-relaxed text-muted">Дані надає WeatherWidget.io. Якщо інформер не завантажився, відкрийте прогноз за посиланням.</p>
          </aside>
        </div>
      </div>
    </section>

'''

MEDIA_PH=f'''    <section class="bg-linen/50 {SEC}" id="media" aria-labelledby="media-title">
      <div class="{CONT}">
        {heading("Натхнення","Відео","media-title")}
        <div class="flex aspect-video w-full items-center justify-center rounded-2xl border border-dashed border-line bg-surface text-muted">Тут буде відео</div>
      </div>
    </section>

'''
VISIT_PH=f'''    <section class="bg-linen/50 {SEC}" id="visit" aria-labelledby="visit-title">
      <div class="{CONT}">
        {heading("Контакти","Контакти","visit-title")}
        <div class="grid grid-cols-1 gap-8 lg:grid-cols-3">
          <div class="flex h-80 items-center justify-center rounded-2xl border border-dashed border-line bg-surface text-muted lg:col-span-2">Тут буде карта</div>
          <div class="{CARD}">Тут буде інформер</div>
        </div>
      </div>
    </section>

'''
MEDIA_TXT=f'''    <section class="bg-linen/50 {SEC}" id="media" aria-labelledby="media-title">
      <div class="{CONT}">
        {heading("Натхнення","Капсульний гардероб: з чого почати","media-title")}
        <div class="{CARD}">
          <p class="mb-4 max-w-3xl text-base leading-relaxed text-muted">Тематичне відео про те, як зібрати капсульний гардероб. Автор: Mademoiselle. Це сторонній матеріал, а не відео Vesti.</p>
          <a class="{PRIMARY}" href="https://www.youtube.com/watch?v=qSIj9YBlaD0" target="_blank" rel="noopener noreferrer">Дивитися на YouTube ↗</a>
        </div>
      </div>
    </section>

'''
VISIT_TXT=f'''    <section class="bg-linen/50 {SEC}" id="visit" aria-labelledby="visit-title">
      <div class="{CONT}">
        {heading("Контакти","Де нас знайти","visit-title")}
        <div class="grid grid-cols-1 gap-6 md:grid-cols-2">
          <div class="{CARD}">
            <address class="mb-4 not-italic text-base leading-relaxed text-muted">НУ «Львівська політехніка», вул. Степана Бандери, 12, Львів — тут створено навчальний проєкт Vesti.</address>
            <a class="{OUTLINE}" href="https://www.google.com/maps/search/?api=1&amp;query=%D0%9B%D1%8C%D0%B2%D1%96%D0%B2%D1%81%D1%8C%D0%BA%D0%B0+%D0%BF%D0%BE%D0%BB%D1%96%D1%82%D0%B5%D1%85%D0%BD%D1%96%D0%BA%D0%B0+%D0%A1%D1%82%D0%B5%D0%BF%D0%B0%D0%BD%D0%B0+%D0%91%D0%B0%D0%BD%D0%B4%D0%B5%D1%80%D0%B8+12" target="_blank" rel="noopener noreferrer">Відкрити на Google Картах ↗</a>
          </div>
          <div class="{CARD}">
            <h3 class="mb-2 font-display text-2xl font-semibold text-ink">Погода у Львові</h3>
            <a class="{OUTLINE}" href="https://forecast7.com/uk/49d8424d03/lviv/" target="_blank" rel="noopener noreferrer">Прогноз погоди ↗</a>
          </div>
        </div>
      </div>
    </section>

'''
MEDIA,VISIT=("","") if S<1 else (MEDIA_PH,VISIT_PH) if S<3 else (MEDIA_TXT,VISIT_TXT) if S<7 else (MEDIA_REAL,VISIT_REAL)
REVBG="bg-linen/50 " if S<1 else ""
NAV_VIDEO=f'<a class="{NAVL}" href="#media">Відео</a>\n        ' if S>=1 else ""
FOOT_VIDEO=f'<li><a class="{FL}" href="#media">Відео</a></li>\n          <li><a class="{FL}" href="#visit">Карта та погода</a></li>\n          ' if S>=1 else ""
HERO_LABEL='<p class="mt-10 text-xs font-semibold uppercase tracking-widest text-cream/80">Цільові показники продукту</p>\n          ' if S>=2 else ""
HERO_UL="mt-3" if S>=2 else "mt-10"
ADDR="Львів, вул. Степана Бандери, 12" if S>=3 else "Львів, Україна"
CTA_CLS=(LIGHT+" mt-2 w-full hover:shadow-lg focus-visible:outline-cream md:mt-0 md:w-auto") if S>=6 else (LIGHT+" w-full md:w-auto")
SCRIPT='{SCRIPT}' if S>=7 else '<script src="js/app.js"></script>'
HEAD_EXTRA='''  <meta name="theme-color" content="#6b1e2e">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Vesti — цифровий гардероб та розумний підбір образів">
  <meta property="og:description" content="Керуй шафою, створюй образи в Look Builder та відстежуй знижки.">
  <meta property="og:locale" content="uk_UA">
  <link rel="icon" href="assets/icons/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/inter-cyrillic-400-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/playfair-display-cyrillic-700-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/images/hero.webp" as="image" fetchpriority="high">
''' if S>=8 else ""
HERO_VIDEO='''      <!-- VIDEO START: фонове локальне відео. muted+playsinline+autoplay+loop дозволяють автозапуск на мобільних;
           poster показується до завантаження; motion-reduce:hidden вимикає анімацію за налаштуванням ОС. -->
      <video class="absolute inset-0 -z-10 h-full w-full object-cover motion-reduce:hidden" autoplay muted loop playsinline preload="none" poster="assets/images/hero.webp" aria-hidden="true" tabindex="-1">
        <source src="assets/video/hero.mp4" type="video/mp4">
      </video>
      <!-- VIDEO END -->
''' if S>=9 else ''
html=f'''<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Vesti — персональний цифровий гардероб: керуй шафою, створюй образи в Look Builder та відстежуй знижки.">
  <title>Vesti — цифровий гардероб та розумний підбір образів</title>
{HEAD_EXTRA}  <link rel="stylesheet" href="css/tailwind.css">
</head>
<body class="bg-cream font-sans text-base leading-relaxed text-ink antialiased">
  <a class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[60] focus:rounded-lg focus:bg-wine focus:px-4 focus:py-3 focus:text-white" href="#main">Перейти до змісту</a>

  <header class="sticky top-0 z-50 border-b border-rule bg-cream/95 shadow-sm backdrop-blur" data-header>
    <div class="mx-auto flex min-h-[76px] w-full max-w-container flex-wrap items-center justify-between gap-x-4 px-4 py-3 lg:min-h-20 lg:flex-nowrap lg:px-6 lg:px-8">
      <a class="inline-flex min-h-11 items-center {FOCUS}" href="index.html" aria-label="Vesti — головна сторінка">
        <img class="h-11 w-auto invert" src="assets/icons/logo.svg" alt="" width="44" height="54">
      </a>
      <nav class="order-last hidden w-full flex-col gap-1 border-t border-rule py-3 lg:order-none lg:flex lg:w-auto lg:flex-1 lg:flex-row lg:items-center lg:justify-center lg:gap-6 lg:border-0 lg:py-0" id="site-navigation" aria-label="Головна навігація">
        <details class="relative">
          <summary class="flex min-h-11 cursor-pointer items-center gap-1 text-base font-medium text-ink hover:text-wine {FOCUS}">Можливості <span class="chevron text-xs transition-transform duration-200" aria-hidden="true">▾</span></summary>
          <ul class="mt-1 rounded-lg border border-rule bg-surface p-2 shadow-ambient lg:absolute lg:left-0 lg:top-full lg:mt-2 lg:w-56">
            <li><a class="flex min-h-11 items-center rounded-lg px-3 text-sm hover:bg-linen {FOCUS}" href="#features">Чому Vesti</a></li>
            <li><a class="flex min-h-11 items-center rounded-lg px-3 text-sm hover:bg-linen {FOCUS}" href="#directions">Шість напрямів</a></li>
            <li><a class="flex min-h-11 items-center rounded-lg px-3 text-sm hover:bg-linen {FOCUS}" href="#capsules">Капсули</a></li>
          </ul>
        </details>
        <a class="{NAVL}" href="#look-builder">Look Builder</a>
        <a class="{NAVL}" href="#how">Як це працює</a>
{NAV_VIDEO}        <a class="{NAVL}" href="#reviews">Відгуки</a>
        <a class="{NAVL}" href="#contacts">Контакти</a>
      </nav>
      <a class="{PRIMARY} hidden lg:inline-flex" href="#look-builder">Створити Look</a>
      <button class="inline-flex h-11 w-11 shrink-0 items-center justify-center rounded-lg border border-line lg:hidden {FOCUS}" type="button" aria-expanded="false" aria-controls="site-navigation" aria-label="Відкрити меню" data-menu-toggle>
        <span class="text-2xl leading-none" aria-hidden="true">☰</span>
      </button>
    </div>
  </header>

  <main id="main">
    <section class="hero-overlay relative isolate overflow-hidden bg-wine-deep bg-cover bg-center text-cream" style="background-image:url(assets/images/hero.webp)" aria-labelledby="hero-title">
{HERO_VIDEO}
      <div class="{CONT} relative py-16 md:py-24 lg:py-32">
        <div class="max-w-2xl">
          <p class="mb-4 inline-block rounded-full border border-cream/40 px-4 py-1 text-sm font-semibold">Цифровий гардероб нового покоління</p>
          <h1 id="hero-title" class="mb-4 font-display text-4xl font-bold leading-tight md:text-5xl lg:text-6xl">Твій цифровий гардероб та розумний підбір образів</h1>
          <p class="mb-8 text-lg leading-relaxed text-cream/90">Керуй шафою без зусиль, створюй стильні луки за секунди у віджеті Look Builder та відстежуй знижки на бажані речі з Vesti.</p>
          <div class="flex flex-col gap-3 sm:flex-row">
            <a class="{LIGHT} w-full md:w-auto" href="#look-builder">Створити свій Look</a>
            <a class="{OUTLINE_L} w-full md:w-auto" href="#how">Як це працює</a>
          </div>
          {HERO_LABEL}<ul class="{HERO_UL} grid grid-cols-1 gap-3 text-sm sm:grid-cols-3">
            <li><strong class="block text-lg text-gold">3–5 с</strong> на вирізання фону</li>
            <li><strong class="block text-lg text-gold">&lt; 300 мс</strong> відгук Look Builder</li>
            <li><strong class="block text-lg text-gold">−5%</strong> поріг price-alert</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="{SEC}" id="features" aria-labelledby="features-title">
      <div class="{CONT}">
        {heading("Чому Vesti","Три речі, які економлять ранок","features-title")}
        <div class="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">{featcards}
        </div>
      </div>
    </section>

    <section class="bg-linen/50 {SEC}" id="directions" aria-labelledby="directions-title">
      <div class="{CONT}">
        {heading("Можливості","Шість напрямів Vesti","directions-title")}
        <!-- Адаптивна сітка: 1 колонка → sm: 2 → lg: 3, gap-6, items-start для незалежного розкриття -->
        <div class="grid grid-cols-1 items-start gap-6 sm:grid-cols-2 lg:grid-cols-3">{six}
        </div>
      </div>
    </section>

    <section class="{SEC}" id="look-builder" aria-labelledby="lb-title">
      <div class="{CONT}">
        {heading("Look Builder","Склади образ за 30 секунд","lb-title")}
        <div class="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-[1fr_1.2fr_1fr]">
          <aside class="{CARD}" aria-label="Речі гардероба">
            <ul class="mb-4 flex flex-wrap gap-2">{chips}</ul>
            <ul class="grid grid-cols-2 gap-3">{items}</ul>
          </aside>
          <figure class="{CARD} flex flex-col items-center justify-center text-center">
            <svg class="mb-3 h-auto w-40 max-w-full" viewBox="0 0 220 300" role="img" aria-label="Приклад образу на полотні: бордовий верх і темні штани">
              <path d="M70 20l40 18 40-18 46 26-16 38-20-8v84H60V76l-20 8-16-38 46-26z" fill="#6B1E2E"/>
              <path d="M66 166h88l8 110h-34l-18-80-18 80H58l8-110z" fill="#2B1B1F" fill-opacity="0.85"/>
            </svg>
            <figcaption class="text-sm text-muted">Перетягни речі сюди · 3 речі на полотні</figcaption>
          </figure>
          <div class="{CARD} flex flex-col gap-3 md:col-span-2 lg:col-span-1">
            <h3 class="font-display text-xl font-semibold text-ink">Образ «Осінній вівторок»</h3>
            <p class="rounded-lg bg-warnbg p-3 text-sm text-warning" role="status">Сорочка зараз у пранні — її не можна додати до образу.</p>
            <button class="{PRIMARY} w-full" type="button">Зберегти Look</button>
            <button class="{OUTLINE} w-full" type="button">Очистити полотно</button>
            <button class="{PRIMARY} w-full" type="button" disabled>Поділитися (скоро)</button>
            <p class="text-sm font-semibold text-success">Усі зміни збережено</p>
          </div>
        </div>
      </div>
    </section>

    <section class="bg-linen/50 {SEC}" id="how" aria-labelledby="how-title">
      <div class="{CONT}">
        {heading("Як це працює","Три кроки до порядку в шафі","how-title")}
        <ol class="grid grid-cols-1 gap-6 md:grid-cols-3">{steps}
        </ol>
      </div>
    </section>

    <section class="{SEC}" id="capsules" aria-labelledby="caps-title">
      <div class="{CONT}">
        {heading("Готові ідеї","Популярні капсули","caps-title")}
        <div class="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">{capcards}
        </div>
      </div>
    </section>

{MEDIA}    <section class="{REVBG}{SEC}" id="reviews" aria-labelledby="rev-title">
      <div class="{CONT}">
        {heading("Відгуки","Що кажуть користувачки","rev-title")}
        <p class="mb-6 text-sm text-muted">Відгуки навчальні, подані як приклади.</p>
        <div class="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">{revcards}
        </div>
      </div>
    </section>

{VISIT}    <section class="{SEC}" id="feedback" aria-labelledby="fb-title">
      <div class="{CONT} grid grid-cols-1 gap-8 lg:grid-cols-2 lg:gap-12">
        <div>
          <h2 id="fb-title" class="mb-3 font-display text-3xl font-bold leading-tight text-ink md:text-4xl">Маєш питання чи ідею?</h2>
          <p class="text-base leading-relaxed text-muted">Напиши нам — відповімо протягом доби та врахуємо побажання в наступних оновленнях.</p>
        </div>
        <form class="{CARD} flex flex-col gap-4" action="#" method="post">{field("name","Ім’я","text")}{field("email","Email","email")}{field("message","Повідомлення","t")}
          <button class="{PRIMARY} w-full md:w-auto md:self-start" type="submit">Надіслати повідомлення</button>
        </form>
      </div>
    </section>

    <section class="bg-wine text-cream" aria-labelledby="cta-title">
      <div class="{CONT} flex flex-col items-start justify-between gap-6 py-12 md:flex-row md:items-center">
        <h2 id="cta-title" class="font-display text-3xl font-bold leading-tight md:text-4xl">Готова навести лад у шафі?</h2>
        <a class="{CTA_CLS}" href="#look-builder">Почати безкоштовно</a>
      </div>
    </section>
  </main>

  <footer class="scroll-mt-[var(--header-offset,88px)] bg-ink py-12 font-sans text-stone-200" id="contacts">
    <div class="{CONT} grid grid-cols-1 gap-8 md:grid-cols-2 lg:grid-cols-4">
      <div>
        <img class="mb-3 h-11 w-auto" src="assets/icons/logo.svg" alt="Vesti" width="44" height="54" loading="lazy">
        <p class="text-sm leading-relaxed">Vesti — персональний цифровий гардероб. Менше хаосу в шафі — більше стилю щодня.</p>
      </div>
      <nav aria-label="Навігація у підвалі">
        <h2 class="mb-2 font-display text-lg font-semibold text-white">Розділи</h2>
        <ul class="text-sm">
          <li><a class="{FL}" href="#features">Можливості</a></li>
          <li><a class="{FL}" href="#look-builder">Look Builder</a></li>
          <li><a class="{FL}" href="#capsules">Капсули</a></li>
        </ul>
      </nav>
      <nav aria-label="Корисні посилання">
        <h2 class="mb-2 font-display text-lg font-semibold text-white">Корисне</h2>
        <ul class="text-sm">
          <li><a class="{FL}" href="#how">Як це працює</a></li>
          <li><a class="{FL}" href="#reviews">Відгуки</a></li>
          {FOOT_VIDEO}
          <li><a class="{FL}" href="#feedback">Зворотний зв’язок</a></li>
        </ul>
      </nav>
      <address class="not-italic">
        <p class="mb-2 font-display text-lg font-semibold text-white">Контакти</p>
        <ul class="text-sm">
          <li><a class="{FL}" href="mailto:hello@vesti.example">hello@vesti.example</a></li>
          <li class="flex min-h-11 items-center">{ADDR}</li>
        </ul>
      </address>
    </div>
    <p class="{CONT} mt-10 border-t border-white/10 pt-6 text-sm">© 2026 Vesti. Навчальний проєкт, НУ «Львівська політехніка».</p>
  </footer>

  <script src="js/app.js" defer></script>
</body>
</html>
'''
import re as _re
html=_re.sub(r'\n *(<a class="nav-link" href="#(?:look-builder|how|media|reviews|contacts)">)',r'\n        \1',html)
open('index.html','w').write(html)
