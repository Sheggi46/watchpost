"""Personal GitHub release notifications through Telegram."""
import json
import os
import re
import sqlite3
import sys
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen

HELP = "/watch owner/repo\n/list\n/remove owner/repo\n/help"


def fetch(url, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = Request(url, data, {"Content-Type": "application/json", "User-Agent": "Watchpost"})
    with urlopen(req, timeout=40) as response:
        return json.load(response)


def latest(repo):
    release = fetch(f"https://api.github.com/repos/{repo}/releases/latest")
    return release["id"], release["tag_name"], release["html_url"]


class Watchlist:
    def __init__(self, db, lookup=latest):
        self.db = db
        self.lookup = lookup
        db.execute("CREATE TABLE IF NOT EXISTS repos (name TEXT PRIMARY KEY, version INTEGER)")

    def rows(self):
        return self.db.execute("SELECT name, version FROM repos ORDER BY name").fetchall()

    def command(self, text):
        parts = text.strip().lower().split()
        if parts == ["/list"]:
            return "\n".join(name for name, _ in self.rows()) or "No subscriptions yet."
        if len(parts) != 2 or parts[0] not in ("/watch", "/remove"):
            return HELP
        cmd, repo = parts
        if not re.fullmatch(r"[a-z0-9-]{1,39}/[a-z0-9_-][a-z0-9_.-]{0,99}", repo):
            return "Use owner/repo."
        with self.db:
            if cmd == "/remove":
                count = self.db.execute("DELETE FROM repos WHERE name=?", (repo,)).rowcount
                return f"Removed {repo}" if count else "Not subscribed."
            if repo in dict(self.rows()):
                return "Already watching."
            if len(self.rows()) >= 8:
                return "Limit reached. Remove a subscription first."
            try:
                version, tag, _ = self.lookup(repo)
            except HTTPError as exc:
                if exc.code == 404:
                    return "No public stable release found."
                raise
            self.db.execute("INSERT INTO repos VALUES (?, ?)", (repo, version))
            return f"Watching {repo} from {tag}"

    def check(self, send):
        for repo, old in self.rows():
            try:
                version, tag, url = self.lookup(repo)
                if old != version:
                    send(f"{repo} · {tag}\n{url}")
                    with self.db:
                        self.db.execute("UPDATE repos SET version=? WHERE name=?", (version, repo))
            except (OSError, ValueError, RuntimeError) as exc:
                print(repo, type(exc).__name__, file=sys.stderr)


def main():
    owner = int(os.environ["OWNER_ID"])
    token = os.environ["BOT_TOKEN"]
    watch = Watchlist(sqlite3.connect("watchpost.db"))

    def telegram(method, **params):
        result = fetch(f"https://api.telegram.org/bot{token}/{method}", params)
        if not result["ok"]:
            raise RuntimeError("Telegram API error")
        return result["result"]

    def send(text):
        telegram("sendMessage", chat_id=owner, text=text)

    offset = 0
    due = 0
    while True:
        try:
            if time.monotonic() >= due:
                watch.check(send)
                due = time.monotonic() + 900
            for update in telegram("getUpdates", offset=offset, timeout=25):
                offset = update["update_id"] + 1
                msg = update.get("message", {})
                if msg.get("chat", {}).get("id") == owner and msg.get("from", {}).get("id") == owner:
                    try:
                        reply = watch.command(msg.get("text", ""))
                    except (OSError, ValueError):
                        reply = "GitHub unavailable. Try again later."
                    send(reply)
        except (OSError, ValueError, RuntimeError) as exc:
            print(type(exc).__name__, "Retrying in 30 seconds", file=sys.stderr)
            time.sleep(30)


if __name__ == "__main__":
    if sys.argv[1:] == ["--demo"]:
        releases = iter([(1, "v1.0", ""), (2, "v1.1", "https://example.org/releases/v1.1")])
        demo = Watchlist(sqlite3.connect(":memory:"), lambda _: next(releases))
        print(demo.command("/watch studio/atlas"))
        demo.check(print)
    else:
        main()
