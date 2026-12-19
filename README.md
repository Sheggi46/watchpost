![Watchpost · Telegram bot](cover.png)

# Watchpost

Follow stable GitHub releases from a private Telegram chat. Watchpost saves the current release ID in SQLite when you subscribe. Every 15 minutes it checks the latest release and sends a link if the ID has changed.

## Try it offline

Run with Python 3.11+ from this directory. The demo uses two fictional releases, an in-memory database and no network.

```console
$ python watchpost.py --demo
Watching studio/atlas from v1.0
studio/atlas · v1.1
https://example.org/releases/v1.1
```

## Connect Telegram

1. Create a dedicated bot with [@BotFather](https://t.me/BotFather) using `/newbot`. Open the new chat and press Start.
2. Set `BOT_TOKEN` to the secret bot token and `OWNER_ID` to your numeric Telegram user ID in the process environment. Keep these out of source control. The script reads environment variables directly.
3. Run `python watchpost.py` and keep the process running. Use one instance per token with long polling and no webhook.
4. Send `/watch cli/cli` in your private chat. Use `/list` to see subscriptions and `/remove cli/cli` to unsubscribe.

Only commands from the configured owner in their private chat are processed. Use a separate working directory per owner. The local file `watchpost.db` stores repository names and release IDs.

## Delivery behavior

- Up to eight public repositories with an existing stable release. GitHub requests are anonymous and share the IP rate limit.
- Only the latest release at poll time is reported. Intermediate releases can be missed.
- Failed sends leave the previous ID in place for a retry. A crash between sending and saving can produce a duplicate.
- Run `python -m unittest -v` for offline tests. The retry test deliberately logs a simulated OSError.

## По-русски

Личный бот для отслеживания релизов GitHub. Для демонстрации запусти `python watchpost.py --demo`. Для реальных уведомлений создай бота через @BotFather, задай переменные окружения `BOT_TOKEN` и `OWNER_ID` (твой числовой ID в Telegram), запусти `python watchpost.py` и отправь боту `/watch cli/cli`. Бот проверяет последний стабильный релиз каждые 15 минут, пока работает процесс.
