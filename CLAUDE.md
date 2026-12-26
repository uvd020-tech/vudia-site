# Сайт вендора Vudia (vudia.site) — контекст проекта

## Что это
Статический сайт вендора Vudia со всеми приложениями: главная, страница «About» и по странице
на каждое опубликованное приложение. Цель — чтобы Vudia находили поисковики и нейросети
(идея Дианы, 22.11.2026; решение Влада «собери сайт вендора» — тот же день).
Образцы: `planning-poker.vudia.site` (до 30.11.2026 назывался `docs.vudia.site`) (robots.txt, sitemap.xml, llms.txt, JSON-LD) и сайты Appfire и
Easy Agile (llms.txt по группам, снимок 22.11.2026 — `~/.claude/projects/D--Projects/memory/
marketplace-apps-status.md`).

## Как устроено
- `data/site.json` — единственный источник текстов: вендор, «About», приложения.
- `build.py` (только стандартная библиотека): `python build.py` пересобирает `index.html`,
  `about/`, `apps/<slug>/`, `404.html`, `robots.txt`, `sitemap.xml`, `llms.txt`.
  Сгенерированные файлы лежат в git — GitHub Pages отдаёт корень репозитория.
- `assets/style.css`, `assets/favicon.svg` — оформление; внешних шрифтов нет.
- Оформление с 01.12.2026 в стиле баннеров листингов Poker и Smart Defaults (просьба Влада «сделай дизайн сайта в стиле
  этих баннеров»): тёмный фон `#0b0d14` с сеткой 28 px, фиолетовое и бирюзовое свечение, моноширинные подписи (`h2`,
  `.eyebrow`, меню, ссылки-«чипы» в карточках), градиент `#a78bfa → #2dd4bf` у кнопки и у двух последних слов
  заголовка главной (`hero_title` в `build.py`). Логотипы приложений `assets/logos/<slug>.png` (144×144) скачаны
  01.12.2026 из листингов Marketplace (`_embedded.logo` в `/rest/2/addons/<key>`); у нового приложения файл класть туда же.
- Google Analytics 4 (добавила Диана 24.11.2026): тег `gtag.js` с `GA_ID = "G-HLG2699H0J"` в `build.py`,
  попадает на все страницы. Ресурс — в аккаунте Google Дианы. Это единственный внешний запрос сайта.
- Предпросмотр: `python -m http.server 8765` в корне репозитория, адрес `http://127.0.0.1:8765/`.

## Откуда взяты тексты (снимок 22.11.2026)
- Названия, подзаголовки и описания — публичные страницы листингов Marketplace (`<meta description>`
  и JSON-LD `SoftwareApplication`). Адрес `/rest/2/addons/<key>` отвечает 410 — не использовать.
- Разделы документации — дословно из `llms.txt` сайтов `docs`, `cost`, `aging` и из `docs/index.md`
  Smart Defaults. «Free for up to 10 users» — страницы Pricing в кабинете, все четыре.
- «About» и часы работы — вкладка Details вендора в кабинете. `info@vudia.site`, `security@vudia.site`.
- Названия на сайте = **названия листингов** (Planning poker+ for Jira — до 12.12.2026 «Poker ++ for Jira», Cost Tracker ++ for Jira,
  Time in Status + Gadget). Прежние названия (Planning Poker for Jira, Cost Tracker by Vudia, Time
  in Status Gadget for Jira) — в `alsoKnownAs`: так приложения названы на своих сайтах документации.

## Адрес документации Poker и Release notes (30.11.2026)
- Сайт документации Poker переехал с `docs.vudia.site` на `planning-poker.vudia.site`. Старый адрес отвечает 301
  на тот же путь (Cloudflare Redirect Rule `docs.vudia.site to planning-poker.vudia.site`, запись `docs` в режиме
  Proxied). Правило и эту запись не удалять: на старый адрес могут вести внешние ссылки.
- У Poker и Smart Defaults есть страницы `release-notes.html` на сайтах документации; в `site.json` пункт «Release
  notes» в `docPages`. У Cost Tracker есть свой `changelog.html`, у Time in Status страницы нет.
- В публичных текстах вместо длинного тире стоит короткое «–» (просьба Влада 30.11.2026).

## Обновление 17.12.2026
- Добавлено CRM (листинг 3433374711, название листинга «CRM», на сайте slug `crm-for-jira`, `seoTitle` «CRM for Jira: …»).
- Time in Status + Gadget переименован в Sumgrid (листинг 3362333248, slug `sumgrid`). Старый адрес `apps/time-in-status-gadget/`
  остался заглушкой с canonical и meta refresh (поле `redirectFrom` в `site.json`, `redirects()` в `build.py`); в sitemap его нет.
- Тексты CRM и Sumgrid взяты из `llms.txt` и meta-описаний сайтов crm.vudia.site и aging.vudia.site.
- Fieldcraft (Custom Fields+) не добавлен: листинг на проверке Atlassian.
- Сборка на Python 3.9: `newline=` в `write_text` не поддерживается, нужна обёртка, патчащая `Path.write_text`.

## Сценарии и вопросы-ответы (18.12.2026)
- В `site.json` у приложения могут быть `useCases` (заголовок + текст) и `faq` (вопрос + ответ). `build.py` выводит их на странице
  приложения и добавляет `FAQPage` в JSON-LD. Заполнены у CRM, Cost Tracker и Sumgrid (18.12.2026), у Planning poker+, Smart Defaults и Spaceprint (27.12.2026, из их faq.html, по просьбе Дианы); тексты — из docs соответствующих сайтов.
  Новые факты не выдумывать, брать из документации приложения.

## Картинки для поиска и нейросетей (18.12.2026)
- Для Poker, CRM, Cost Tracker, Sumgrid в `site.json` есть `image` и `imageAlt`: баннер листинга в `assets/screens/<slug>.png`
  (hero-картинка листинга, `product-listing/files/<id>?fileType=image&mode=full-fit`). `build.py` выводит `og:image`, `twitter:image`
  (summary_large_image), `image` + `screenshot` в JSON-LD и видимую картинку с alt на странице. Сменили баннер в листинге — заменить файл.

## Новое оформление (18.12.2026, по просьбе Дианы)
- Диане нравятся caelor.com и ikuteam.com, не нравилась сетка на фоне. Тёмный стиль с сеткой (01.12.2026, по просьбе Влада)
  заменён светлым: фон `#f8f7fb`, градиент фиолетовый/бирюзовый/янтарный вверху страницы (`body::before`, на главной выше —
  `body:has(.hero)`), плавающая стеклянная шапка с кнопкой «Atlassian Marketplace», тёмные кнопки-таблетки, лёгкий крупный
  заголовок (вес 300), тёмный подвал с большой надписью Vudia. Сетки нет. Прежний CSS — в истории git (коммит до этого).

## Страница приложения в формате лендинга (18.12.2026, образец Caelor, пока только CRM)
- Если у приложения в `site.json` есть блок `landing` (+ `shortName`), `build.py` (`app_landing`) строит страницу как лендинг: градиентный
  герой с огромным названием и снимком, фраза + две кнопки, блок «проблема» (3 карточки), карусель скриншотов, сценарии, FAQ на
  `<details>`, финальный блок с призывом и под ним одна строка: документация, почта, security. «At a glance» и ссылки на политики
  убраны нарочно 18.12.2026 (коммиты 0472fe5, 7dd3f33: политики есть на сайте документации) — не возвращать. Без `landing` страница остаётся прежней.
  Скриншоты CRM — картинки из листинга (`assets/screens/crm/*.jpg`), снимок героя вырезан из баннера (`assets/screens/crm-board.png`).
  Тексты карточек и подписей взяты из документации CRM и из самих картинок листинга; отзывов, цифр и значков клиентов нет.

## Правила
- Тексты не придумывать: новый факт — с источником в этом файле. Цифр установок, клиентов,
  рейтингов не писать (устаревают); `AggregateRating` и `Offer` в разметку не добавлять.
- Приложение добавляется в `site.json` только после перехода листинга в PUBLIC (Spaceprint —
  пока SUBMITTED, Dealtrail CRM — SUBMITTED).
- После правки `site.json` или `build.py` — `python build.py`, коммит и пуш вместе с результатом.
- Репозиторий должен быть **публичным**: бесплатный GitHub Pages не публикует закрытые репозитории
  (`D:\Projects\Домен и сайты vudia.site.md`). Секретов здесь нет, только публичные тексты.

## Публикация — сделана (на 22.11.2026)
Влад 22.11.2026 выбрал «Опубликовать на vudia.site». Сделано в тот же день:
- публичный репозиторий `uvd020-tech/vudia-site` (ветка `main`), файл `CNAME` с `vudia.site`;
- GitHub Pages включены (`main`, `/`), `cname` = `vudia.site`, сборка `built`;
- Cloudflare (DNS only, TTL Auto), добавлены вручную через Playwright после входа Влада:
  четыре A у `vudia.site` — `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
  (сверены с документацией GitHub и `api.github.com/meta`) и CNAME `www` → `uvd020-tech.github.io`.
  MX и TXT (почта, SPF, DKIM, Google) не тронуты;
- проверка: `http://vudia.site/` — 200, `robots.txt`, `sitemap.xml`, `llms.txt`, `about/`,
  `apps/smart-defaults/` — 200, несуществующая страница — 404, `http://www.vudia.site/` — 301 на
  `http://vudia.site/`.

**HTTPS — включён 22.11.2026.** Сразу после записей в Cloudflare `PUT .../pages https_enforced=true`
отвечал «The certificate does not exist yet»; 30 попыток в течение ~30 минут (раз в минуту) не помогли.
Документация GitHub: DNS-проверка запускается при установке или смене домена, при зависании — убрать домен и
задать заново. Домен я задал файлом `CNAME` до появления DNS-записей. Сделано: `PUT .../pages -F cname=null`,
затем `PUT .../pages -f cname=vudia.site` (в истории два коммита от GitHub: `Delete CNAME`, `Create CNAME`;
сборка по промежуточному коммиту `Delete CNAME` дала `errored`, по `dcca093` — `built`). После этого
`https_enforced=true`, сертификат Let's Encrypt для `CN=vudia.site` до 20.02.2027. Проверка: `https://vudia.site/`
и страницы сайта — 200, `http://vudia.site/` — 301 на https, `www` — 301 на `https://vudia.site/`.
Продлевает сертификат GitHub сам (сроки продления не проверял).

**Кто имеет доступ (на 22.11.2026 21:07 UTC):** репозиторий — `uvd020-tech` (admin) и приглашённый
`Dbelokon-cpu` (Диана, логин назвал Влад; право `write`, приглашение отправлено, на момент записи не
принято). Cloudflare — только `uvd020@gmail.com` (Super admin); для правки текстов Cloudflare не нужен.

## Google Search Console (подан 22.11.2026, по часам консоли 23.11 00:5x МСК)
- Свойство типа «Domain» `vudia.site` (`sc-domain:vudia.site`, покрывает все поддомены, http и https) создано
  в аккаунте Google, открытом в окне Playwright (аватар «V», почту не видел). Владение подтверждено способом
  «Domain name provider»: в Cloudflare добавлена TXT-запись `@` = `google-site-verification=Jhsh0PZZ…`.
  **Эту запись не удалять** — иначе подтверждение слетит (так сказано в окне Google).
- Кнопку «Start verification» (выдаёт Google доступ к DNS-аккаунту Cloudflare) не нажимал — выбрал ручную TXT-запись.
- Другая TXT `google-site-verification=UFEz6l…` у `vudia.site` была раньше: токен отличается, значит выдан
  другому аккаунту Google (чьему — не знаю). Обе записи сосуществуют.
- Sitemap `https://vudia.site/sitemap.xml` подан; сразу после подачи статус был «Couldn't fetch», Live test в
  URL Inspection показал «URL is available to Google / Page can be indexed», затем статус стал «Success»,
  найдено 6 страниц. Почему был «Couldn't fetch», не установлено (документация Google называет и временные ошибки).
- В списке Sitemaps того же свойства уже были `docs`, `aging`, `crm`, `cost`.vudia.site/sitemap.xml (подача
  12–13.11.2026, Success; кто подавал — не знаю).
- «Request indexing» для страниц не нажимал.

## Bing Webmaster Tools (подан 22.11.2026 ~22:20 UTC)
- Вход: «Sign in» → Google → `uvd020@gmail.com` (выбор Влада; в браузере также есть `uvdtest@gmail.com`). Согласие
  Google — только имя, фото и почта (`openid profile email`). Аккаунт Bing Webmaster Tools у `uvd020` создан в этот
  день (при входе показан экран «Welcome», сайтов не было).
- «Import from GSC» не использовал (отдельный доступ Bing к Search Console) — сайт добавлен вручную: `https://vudia.site/`.
- Проверка владения — CNAME в Cloudflare (DNS only): `32680e9b20700835e3ebc1152d81cf77` → `verify.bing.com`.
  **Не удалять.** После «Verify» открылся дашборд сайта; явной надписи «Verified» не видел.
- Sitemap `https://vudia.site/sitemap.xml` подан, статус «Submitted — Processing», найдено 0 (на момент записи);
  Bing пишет, что данные появятся до 48 часов.
- Раньше `docs.vudia.site` подтверждали в Bing другим аккаунтом (CNAME `3cdd5c…docs.vudia.site` → `verify.bing.com`);
  чьим — не знаю. Обновить статус sitemap позже: `bing.com/webmasters/sitemaps?siteUrl=https%3A%2F%2Fvudia.site%2F`.

В кабинете Cloudflare в окне Playwright вход — кнопка «Continue as uvd020@gmail.com using Google»
на `dash.cloudflare.com/login` (пароль не нужен). Аккаунт Cloudflare: `308a8bafcbd481223525f928f1f5ffaa`.

## Трафик на статьи блога (20.12.2026)
- На страницах приложений блок «Guides for <app>» (`app_guides` в `build.py`): свои статьи, у которых в `ctas` есть ссылка на
  страницу этого приложения. На главной — «Latest guides», шесть новых статей. Новая статья попадает туда сама.
- IndexNow: ключ в файле `60845a7e617f43e6b80b210f6bcb4079.txt` в корне (не удалять). После публикации новых страниц отправить их адреса:
  `curl -X POST https://api.indexnow.org/indexnow -H 'Content-Type: application/json' -d '{"host":"vudia.site","key":"60845a7e617f43e6b80b210f6bcb4079","urlList":[...]}'`
  (Bing, Yandex и др.; Google IndexNow не принимает — для него «Request indexing» в Search Console).

## Правки по дизайн-ревью (22.12.2026, по просьбе Дианы)
- Шрифт Figtree (переменный, OFL) лежит в `assets/fonts/` и подключён через `@font-face`: раньше стоял системный Avenir Next, а на Windows его нет. Внешних запросов не добавилось.
- Шкала размеров шрифта (rem): .8125 .875 .9375 1.0625 1.25 1.5 2 2.5 3 3.5 4.5. Новые размеры брать из неё.
- Главная: под заголовком фраза о пользе и две кнопки (See our apps, Atlassian Marketplace), второй заголовок теперь «Our apps»; карточки по три в ряд, неполный последний ряд по центру (flex).
  Блок «About» узкий, без фразы про Forge; ссылка «All articles» справа от «Latest guides».
- Подвал в четыре колонки: Vudia, Apps (из `site.json`), Company, Support (`/about/#policies`, security).
- Картинка для превью ссылок `assets/og/vudia.png` (1200×630) — у всех страниц без своей `image` (`DEFAULT_OG` в `build.py`).
- Названия приложений = названия листингов, не менять (Диана, 22.12.2026). Числа установок и оценок не добавлять.

## Ревью страницы CRM (22.12.2026, по просьбе Дианы)
- Первый экран лендинга: сначала огромное название, под ним фраза `heroTitle`. На телефоне снимок героя показан крупно (левая часть, `width: 190%`).
- Карусель CRM начинается не с доски сделок (она уже на первом экране), доска — последний слайд.
- Вопросы-ответы на лендинге: тёмные, обычного размера, в два столбца. Сценарии: заголовки одного размера, цветом выделен только 01.
- Карточки статей (`.rel-grid`) — flex, неполный последний ряд по центру; ссылка «All articles» справа от заголовка.
- Вопрос «Do I need a separate login?» заменён на «How do I open the app?» (факт о платформе → польза).

## Названия сверены с Marketplace (23.12.2026, по просьбе Дианы)
- Источник — `marketplace.atlassian.com/rest/2/addons/vendor/948520489` (поле `name`). Cost Tracker ++ for Jira → «Cost Tracker»,
  Smart Defaults → «Smart Defaults: Prefill Default Values for Jira» (`shortName` «Smart Defaults»). Старые названия — в `alsoKnownAs`.
  Сменилось название листинга — сверить заново тем же адресом.

## Шапка и главный экран (23.12.2026, по просьбе Дианы)
- При прокрутке меню становится прозрачным стеклом (класс `scrolled` у `header.site`, скрипт в `layout()`).
- Кнопки «See our apps» и «Atlassian Marketplace» на главном экране убраны: дублировали меню и блок «Our apps» сразу под ними.
  Ряд ссылок на приложения с логотипами (`.hero-apps`), стоявший вместо них, убран 25.12.2026 по просьбе Дианы: на первом экране только заголовок и подзаголовок.

## Кнопка «Ask a question» под вопросами-ответами (26.12.2026, по просьбе Дианы)
- На страницах приложений с `faq` под блоком вопросов кнопка ведёт на форму «Ask a question» портала Vudia Support
  (`portal/1/create/2`). Поле формы «Which app is it about?» (`customfield_10181`, то же, что в «Suggest an improvement»)
  добавлено в эту форму в тот же день, обязательное; ссылка заполняет его через `?customfield_10181=<id варианта>`.
  Соответствие slug → id варианта — `ASK_APP_OPTION` в `build.py`. Новое приложение: сначала вариант в поле Jira, потом id сюда.
