<p align="center"><img src="cover.png" width="480" alt="Watchpost"></p>

<p align="center"><strong>Follow new stable GitHub releases from a private Telegram chat.</strong></p>

<p align="center">Python 3.11+ · Telegram · GitHub API</p>

<p align="center"><a href="#quick-start">Quick start</a> &nbsp; · &nbsp; <a href="#screenshots">Screenshots</a> &nbsp; · &nbsp; <a href="README.ru.md">Русский</a></p>

![Follow studio/atlas at v1.0, then get the link when the example feed reaches v1.1.](media/demo.gif)

*Illustrated replay of local sample data.* Follow studio/atlas at v1.0, then get the link when the example feed reaches v1.1.

## Quick start

Run from the repository root with Python 3.11 or later. Only the standard library is needed.

```sh
python watchpost.py --demo
```

## Screenshots

<a href="media/terminal.png"><img width="49%" src="media/terminal.png" alt="Local command output"></a>
<a href="media/result.png"><img width="49%" src="media/result.png" alt="Final replay step"></a>

The first image shows formatted output from a local run. The second shows the last step of the replay.

Open [media/replay.html](media/replay.html) locally to move through the example with the arrow keys. This walkthrough uses fixed data and makes no network requests.

## Connect Telegram

1. Create a dedicated bot with [@BotFather](https://t.me/BotFather) using `/newbot`. Open the new chat and press Start.
2. Set `BOT_TOKEN` to the secret bot token and `OWNER_ID` to your numeric Telegram user ID in the process environment. Keep these out of source control. The script reads environment variables directly.
3. Run `python watchpost.py` and keep the process running. Use one instance per token with long polling and no webhook.
4. Send `/watch cli/cli` in your private chat. Use `/list` to see subscriptions and `/remove cli/cli` to unsubscribe.

The bot checks for new stable releases every 15 minutes. The bot checks for new stable releases every 15 minutes. Only commands from the configured owner in their private chat are processed. Use a separate working directory per owner. The local file `watchpost.db` stores repository names and release IDs.

### Delivery behavior

- Up to eight public repositories with an existing stable release. GitHub requests are anonymous and share the IP rate limit.
- Only the latest release at poll time is reported. Intermediate releases can be missed.
- Failed sends leave the previous ID in place for a retry. A crash between sending and saving can produce a duplicate.

## Tests

Run `python -m unittest -v` from the repository root. [View tests](test_watchpost.py)

**Covered scenarios**
Subscription removal, input validation, duplicate suppression and failed delivery.

---

[All projects](https://github.com/Sheggi46) · [Source](watchpost.py) · [Report an issue](https://github.com/Sheggi46/watchpost/issues)
