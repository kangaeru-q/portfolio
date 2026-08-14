# Crypto Freelance Portfolio

Пакет для выхода на первых **международных** крипто-заказчиков: 3 демо-кейса + портфолио-сайт (EN) + аутрич-кит (EN-шаблоны). Оплата — USDT.

**Сайт в интернете:** https://kangaeru-q.github.io/portfolio/
**Репозиторий:** https://github.com/kangaeru-q/portfolio

## Структура
```
crypto-portfolio/
├── index.html             # портфолио-сайт (one-page, тёмный web3-стиль)
├── css/style.css
├── js/main.js
├── demos/                 # живые демо для кейсов
│   ├── presale-landing/   # кейс 1: лендинг мемкоин-пресейла (HTML)
│   ├── tg-bot/            # кейс 2: реферал/раздача-бот (Python + Telegram API)
│   └── parser/            # кейс 3: монитор DEXScreener → Telegram/CSV (Python)
└── outreach/              # НЕ в git: стратегия и шаблоны (приватно, локально)
    ├── outreach-kit.md    # план (международный): каналы, цели, тактика, прайс, глоссарий
    ├── dm-templates-en.md # EN-шаблоны DM (основные, ссылки уже вписаны)
    └── targets-list.md    # список целей для первых DM (свежие проекты)
```

## Обновление сайта
1. Правь файлы в `C:\Users\Noname\crypto-portfolio`.
2. `git add . && git commit -m "описание" && git push` — сайт обновится автоматически за ~1 минуту.

## Кейсы 2 и 3 (запуск локально)
- `demos/tg-bot/`: `pip install -r requirements.txt`, токен от @BotFather → `python bot.py`.
- `demos/parser/`: `pip install -r requirements.txt`, токен + chat_id → `python monitor.py`.

## Чек-лист аутрича (осталось)
- [x] Сайт задеплоен: https://kangaeru-q.github.io/portfolio/
- [x] Telegram подключён (https://t.me/nederet)
- [x] Ссылки вписаны в `dm-templates-en.md`
- [ ] Зарегистрироваться на **Dework + Gitcoin** (баунти, оплата в крипте).
- [ ] Создать таблицу трекинга (см. outreach-kit.md §5).
- [ ] Найти первые 20 целей на X/DEXScreener и отправить первые 10 EN-DM.
