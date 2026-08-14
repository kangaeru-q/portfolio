# Crypto Freelance Portfolio

Пакет для выхода на первых **международных** крипто-заказчиков: 3 демо-кейса + портфолио-сайт (EN) + аутрич-кит (EN-шаблоны). Оплата — USDT.

## Структура
```
crypto-portfolio/
├── portfolio/            # портфолио-сайт (one-page, тёмный web3-стиль)
│   ├── index.html
│   ├── css/style.css
│   └── js/main.js
├── demos/                # живые демо для кейсов
│   ├── presale-landing/  # кейс 1: лендинг мемкоин-пресейла (HTML)
│   ├── tg-bot/           # кейс 2: реферал/раздача-бот (Python + Telegram API)
│   └── parser/           # кейс 3: монитор DEXScreener → Telegram/CSV (Python)
└── outreach/
    ├── outreach-kit.md    # план (международный): каналы, цели, тактика, прайс, глоссарий
    └── dm-templates-en.md # EN-шаблоны DM (основные, для международки)
```

## Как запустить локально
Просто открой `portfolio/index.html` в браузере (демо-лендинг тоже статический).
Кейсы 2 и 3: см. `README` в их папках (файлы `bot.py` / `monitor.py` + `requirements.txt`).

## Деплой портфолио (бесплатно, 5 минут)
1. Заведи аккаунт на **github.com**.
2. `git init && git add . && git commit -m "portfolio"` в папке `crypto-portfolio`.
3. Создай репозиторий на GitHub и запушь.
4. Открой **vercel.com** → Import repo → Deploy (нужен аккаунт, бесплатно).
5. Получишь ссылку вида `portfolio.vercel.app` — её и вставляй в DM-шаблоны.

## Перед запуском аутрича (чек-лист)
- [x] `portfolio/index.html` — Telegram подключён (https://t.me/nederet).
- [ ] Вставить свои ссылки GitHub/Vercel в `outreach/dm-templates-en.md`.
- [ ] Зарегистрироваться на **Dework + Gitcoin** (баунти, оплата в крипте).
- [ ] Создать таблицу трекинга (см. outreach-kit.md §5).
- [ ] Найти первые 20 целей на X/DEXScreener и отправить первые 10 EN-DM.
