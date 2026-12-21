# Архив скиллов для AI-моушна

Резервная копия скиллов (skills) для Claude, найденных на [prompt-motion.com](https://prompt-motion.com/) (на 21.12.2026 там 6 скиллов). Задача архива — сохранить их, даже если сайт или исходные репозитории пропадут.

Все 6 репозиториев скопированы **целиком**. Поэтому кроме 6 «главных» скиллов здесь лежат и соседние из тех же репозиториев: всего **347 скиллов**, полный список в [SKILLS.md](SKILLS.md).

## Лицензии и авторство
Код не изменён и не мой: права принадлежат авторам. Каждый источник распространяется под открытой лицензией, которая разрешает копирование и распространение при сохранении лицензии; файлы лицензий лежат в папках источников.

| Источник | Автор | Лицензия |
|---|---|---|
| Leonxlnx/cinetic | Leon Lin (@LexnLin) | MIT |
| Leonxlnx/taste-skill | Leon Lin (@LexnLin) | MIT |
| MengTo/Skills | Meng To (@MengTo) | MIT |
| Rieranthony/product-film-skill | Anthony Riera (@anthonyriera) | MIT |
| buildfastwithai/buildfast-skills | Build Fast with AI | MIT |
| heygen-com/hyperframes-community-skills | HeyGen и сообщество | Apache-2.0 |

## 6 скиллов с prompt-motion.com

| # | Скилл | Что делает | Стек | Где в архиве | Оригинал |
|---|---|---|---|---|---|
| 1 | **cinetic** (+ cinetic-studio) | Продуктовый «кинематографичный» фильм из концепта, бренда и музыки | Remotion 4, Node 22+, ffmpeg | `sources/Leonxlnx__cinetic/skills/cinetic` | [github](https://github.com/Leonxlnx/cinetic) · [пример](https://prompt-motion.com/lexnlin-6161a6) |
| 2 | **design-taste-frontend** (Taste Skill 2.6) | Арт-дирекция для сайтов, лендингов, дашбордов + проверка в браузере | Node 22+ | `sources/Leonxlnx__taste-skill/skills/taste-skill` | [github](https://github.com/Leonxlnx/taste-skill) · [пример](https://prompt-motion.com/lexnlin-f9b3bd8) |
| 3 | **html-demo** | «Живое» окно приложения в HTML вместо записи экрана: шаги, курсор, кадр = функция времени | React или чистый JS | `sources/MengTo__Skills/agent-skills/web-design/html-demo` | [github](https://github.com/MengTo/Skills/tree/main/agent-skills/web-design/html-demo) · [пример](https://prompt-motion.com/mengto-a7f4679) |
| 4 | **product-film** | Launch-ролик на реальных компонентах продукта: интервью → бренд-кит → сценарий → музыка → рендер | Remotion, Claude Code plugin | `sources/Rieranthony__product-film-skill/plugins/product-film` | [github](https://github.com/Rieranthony/product-film-skill) · [пример](https://prompt-motion.com/anthonyriera-9b1b2a) |
| 5 | **session-story** | Анимированный фильм о типичной сессии агента с пользователем, по реальным цитатам | HyperFrames, p5.brush | `sources/heygen-com__hyperframes-community-skills/skills/session-story` | [github](https://github.com/heygen-com/hyperframes-community-skills/tree/master/skills/session-story) · [пример](https://prompt-motion.com/jake11moran-a269c4) |
| 6 | **generative-film** | Фильм 45–120 с, каждый кадр нарисован кодом, музыка синтезирована и стоит в бит | Python: pycairo, numpy | `sources/buildfastwithai__buildfast-skills/generative-film-skill` | [github](https://github.com/buildfastwithai/buildfast-skills/tree/main/generative-film-skill) · [пример](https://prompt-motion.com/buildfastwithai-53234e) |

Соседние скиллы, которые пригодятся для видео: `motion-studio-skill`, `talking-avatar-skill` (buildfast); `vox-explainer`, `camera-3d-captions`, `day-in-my-life`, `duo`, `p5-paint-animation` (hyperframes); `review-video-scenes`, `long-video-to-short`, `techniques-short`, `video-to-superprompt` (MengTo).

## Как установить скилл из архива
- **Claude Code:** скопировать папку скилла (ту, где лежит `SKILL.md`) в `~/.claude/skills/<имя>/` или в `.claude/skills/<имя>/` проекта.
- **claude.ai:** заархивировать папку скилла в .zip с `SKILL.md` внутри и загрузить в настройках скиллов.
- **Оригинальные команды** (пока источники живы):
  - `npx skills add Leonxlnx/cinetic`
  - `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`
  - `npx skills add MengTo/Skills --skill html-demo`
  - `/plugin marketplace add Rieranthony/product-film-skill` → `/plugin install product-film@product-film-skill`
  - `npx skills add heygen-com/hyperframes-community-skills --skill session-story`
  - `npx skills@latest add https://github.com/buildfastwithai/buildfast-skills`

## Версии
Снимки сделаны 21.12.2026 без истории git. Точные коммиты источников:

| Источник | Коммит | Дата коммита |
|---|---|---|
| Leonxlnx/cinetic | `3f7836b6b7b49f09c4b9768d8930b1ca8004164b` | 2026-12-19 |
| Leonxlnx/taste-skill | `bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb` | 2026-12-17 |
| MengTo/Skills | `e822e1e038c94172ed35ecf986c81249795bb7a8` | 2026-12-21 |
| Rieranthony/product-film-skill | `fe11efc429d5903e37274d0b294e1b95745b2881` | 2026-09-26 |
| buildfastwithai/buildfast-skills | `761bde88bd0423ff56900f024bcbdfb4195dded7` | 2026-11-18 |
| heygen-com/hyperframes-community-skills | `ba7a0bb6d3567d124c51f6074625043bfe0b32eb` | 2026-09-24 |

Чтобы обновить архив: склонировать источники заново, сравнить коммиты с таблицей и заменить папку в `sources/`.

## Тесты (Claude, 21.12.2026)
Исходники лежат в `tests/`, вспомогательные скрипты (рендер, звук, самопроверка) — в `tools/`.

| Тест | Скилл | Ролик | Что узнали |
|---|---|---|---|
| `tests/1-generative-film-CAFEA` | generative-film | «CAFEA», история кофе на румынском, 45 с, 1920×1080, всё нарисовано кодом, музыка синтезирована | Работает «из коробки» (pycairo + numpy, шрифты с GitHub). **Баг:** `engine.chaikin(..., closed=False)` всё равно замыкает линию (`np.roll`) — для открытых линий нужна своя функция (`chaikin_open` в film.py). Дрожание «ризографа» каждые 3 кадра — часть стиля, детектор скачков на него срабатывает. |
| `tests/2-html-demo-AIMontagneur` | html-demo | «Как делается ролик»: бриф → стоп-кадры → рендер → проверка → готово, 32 с | Движок на чистом JS (`step-window.js`) подходит для съёмки в видео: `DEMO.seek(t)` + скриншот. CSS-анимации шагов при съёмке надо выключить и проявлять контент от `t`, иначе кадры зависят от реального времени. |
| `tests/3-cinetic-NORD-teaser` | cinetic | Вертикальный тизер кофейни NORD, 13 с, 1080×1920 (концепт «одно предложение») | Remotion рендерит через системный Chrome: `CINETIC_BROWSER=/usr/bin/google-chrome CINETIC_GL=swangle`. Звуки скилл качает из сети (`sfx.mjs`) — без доступа звук синтезирован. В `PhoneDrop` английские строки (Reply, Sent, Carrier) — заменены на румынские (`PhoneDrop.localized.tsx`). Встроенный `frames.mjs check` полезен: нашёл 31 % неподвижных кадров → после правок 8 %. |
