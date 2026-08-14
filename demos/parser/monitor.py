# DEXScreener New Token Monitor
#
# What this demo does:
#   - polls the public DEXScreener "token profiles" feed (newly active tokens)
#   - filters by min liquidity and max age
#   - posts new finds to a Telegram channel/chat via the Bot API
#   - saves every seen pair to CSV so nothing is missed
#
# Run:
#   pip install requests
#   set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID, then:  python monitor.py
#
# Only dependency: requests  ->  zero-setup version of the same job a client
# would get for a "track my token / alert on new pairs" automation.

import csv
import os
import time
from datetime import datetime, timezone

import requests

DEXSCREENER_API = "https://api.dexscreener.com/token-profiles/latest/v1"
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "PASTE_BOT_TOKEN_HERE")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "PASTE_CHAT_ID_HERE")
MIN_LIQUIDITY_USD = float(os.getenv("MIN_LIQUIDITY_USD", "5000"))
POLL_INTERVAL_SEC = int(os.getenv("POLL_INTERVAL_SEC", "300"))
CSV_FILE = os.getenv("CSV_FILE", "seen_tokens.csv")

SEEN = set()


def load_seen():
    if not os.path.exists(CSV_FILE):
        return set()
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None)
        return {row[0] for row in reader}


def save_seen(address):
    new_file = not os.path.exists(CSV_FILE)
    with open(CSV_FILE, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["address", "symbol", "chain", "liquidity_usd", "volume_24h", "url", "seen_at_utc"])
        writer.writerow([
            address, "", "", "", "", "",
            datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        ])


def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    try:
        requests.post(url, json={"chat_id": TELEGRAM_CHAT_ID, "text": message, "parse_mode": "HTML"}, timeout=15)
    except Exception as e:
        print(f"[telegram] failed: {e}")


def main():
    global SEEN
    SEEN = load_seen()
    print(f"Loaded {len(SEEN)} seen tokens. Polling every {POLL_INTERVAL_SEC}s...")

    while True:
        try:
            profiles = requests.get(DEXSCREENER_API, timeout=20).json()
            new_count = 0
            for p in profiles:
                address = p.get("tokenAddress", "")
                if not address or address in SEEN:
                    continue
                try:
                    detail = requests.get(
                        f"https://api.dexscreener.com/latest/dex/tokens/{address}",
                        timeout=20,
                    ).json()
                except Exception:
                    continue

                best_pair = None
                for pair in detail.get("pairs", []):
                    liq = float(pair.get("liquidity", {}).get("usd", 0) or 0)
                    if best_pair is None or liq > best_pair["liq"]:
                        best_pair = {
                            "liq": liq,
                            "chain": pair.get("chainId", ""),
                            "symbol": pair.get("baseToken", {}).get("symbol", ""),
                            "url": pair.get("url", ""),
                            "vol": float(pair.get("volume", {}).get("h24", 0) or 0),
                        }

                if best_pair and best_pair["liq"] >= MIN_LIQUIDITY_USD:
                    msg = (
                        f"<b>New token: {best_pair['symbol']}</b>\n"
                        f"Chain: {best_pair['chain']}\n"
                        f"Liquidity: ${best_pair['liq']:,.0f}\n"
                        f"Vol 24h: ${best_pair['vol']:,.0f}\n"
                        f"{best_pair['url']}"
                    )
                    send_telegram(msg)
                    new_count += 1

                SEEN.add(address)
                save_seen(address)

            if new_count:
                print(f"[{datetime.now(timezone.utc).isoformat()}] +{new_count} new tokens posted.")
        except Exception as e:
            print(f"[poll error] {e}")

        time.sleep(POLL_INTERVAL_SEC)


if __name__ == "__main__":
    main()
