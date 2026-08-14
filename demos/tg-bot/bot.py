# Telegram Giveaway / Referral Bot
#
# What this demo does:
#   - /start with a referral link tracks who invited whom
#   - users earn points for joining + for each successful referral
#   - /wallet stores a user's wallet address (for airdrop claiming)
#   - /top shows the leaderboard
#   - admins can broadcast a message to all users
#   - all data is stored in data.json (drop-in replaceable with a DB)
#
# Run:
#   pip install pyTelegramBotAPI
#   set BOT_TOKEN, then:  python bot.py
#
# Get a token from @BotFather -> /newbot

import json
import os
import time

import telebot
from telebot import types

BOT_TOKEN = os.getenv("BOT_TOKEN", "PASTE_YOUR_TOKEN_HERE")
ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip()]
POINTS_PER_JOIN = 10
POINTS_PER_REFERRAL = 50

DATA_FILE = "data.json"

bot = telebot.TeleBot(BOT_TOKEN)


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"users": {}, "total_joins": 0}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_user(data, user_id, username=None):
    uid = str(user_id)
    if uid not in data["users"]:
        data["users"][uid] = {
            "username": username,
            "referrer": None,
            "referrals": 0,
            "points": POINTS_PER_JOIN,
            "wallet": None,
            "joined_at": int(time.time()),
        }
    elif username:
        data["users"][uid]["username"] = username
    return data["users"][uid]


@bot.message_handler(commands=["start"])
def start(message):
    data = load_data()
    user = get_user(data, message.from_user.id, message.from_user.username)

    # referral tracking: /start ref_<user_id>
    if len(message.text.split()) > 1:
        ref = message.text.split()[1]
        if ref.startswith("ref_"):
            ref_id = ref[4:]
            if ref_id != str(message.from_user.id) and ref_id in data["users"]:
                if not user["referrer"]:
                    user["referrer"] = ref_id
                    data["users"][ref_id]["referrals"] += 1
                    data["users"][ref_id]["points"] += POINTS_PER_REFERRAL
                    try:
                        bot.send_message(
                            ref_id,
                            "🎉 You got a new referral! "
                            f"+{POINTS_PER_REFERRAL} points. "
                            "Your balance: "
                            f"{data['users'][ref_id]['points']} pts",
                        )
                    except Exception:
                        pass

    save_data(data)
    bot.reply_to(
        message,
        f"Welcome! You earned {POINTS_PER_JOIN} points for joining.\n\n"
        "Your referral link:\n"
        f"https://t.me/{bot.get_me().username}?start=ref_{message.from_user.id}\n\n"
        f"Balance: {user['points']} pts\n"
        "Invite friends (+50 pts each).\n"
        "Commands:\n"
        "/wallet <address> — save your wallet\n"
        "/balance — check points\n"
        "/referrals — your invitees\n"
        "/top — leaderboard",
        reply_markup=types.InlineKeyboardMarkup().add(
            types.InlineKeyboardButton("Invite friends", switch_inline_query="Join and earn!")
        ),
    )


@bot.message_handler(commands=["wallet"])
def wallet(message):
    parts = message.text.split()
    if len(parts) < 2:
        bot.reply_to(message, "Usage: /wallet <address>  e.g. /wallet TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t")
        return
    data = load_data()
    user = get_user(data, message.from_user.id)
    user["wallet"] = parts[1]
    save_data(data)
    bot.reply_to(message, f"Wallet saved: {parts[1]}\nIt will be used for the airdrop claim.")


@bot.message_handler(commands=["balance"])
def balance(message):
    data = load_data()
    user = get_user(data, message.from_user.id)
    bot.reply_to(message, f"Your balance: {user['points']} pts\n"
                          f"Referrals: {user['referrals']}\n"
                          f"Wallet: {user['wallet'] or 'not set'}")


@bot.message_handler(commands=["referrals"])
def referrals(message):
    data = load_data()
    uid = str(message.from_user.id)
    if uid not in data["users"]:
        bot.reply_to(message, "Run /start first.")
        return
    bot.reply_to(message, f"You invited {data['users'][uid]['referrals']} people.")


@bot.message_handler(commands=["top"])
def top(message):
    data = load_data()
    ranking = sorted(data["users"].values(), key=lambda u: u["points"], reverse=True)[:10]
    lines = ["🏆 Leaderboard:\n"]
    for i, u in enumerate(ranking, 1):
        name = u["username"] or "user"
        lines.append(f"{i}. @{name} — {u['points']} pts ({u['referrals']} refs)")
    bot.reply_to(message, "\n".join(lines))


@bot.message_handler(commands=["broadcast"])
def broadcast(message):
    if message.from_user.id not in ADMIN_IDS:
        return
    text = message.text[len("/broadcast"):].strip()
    if not text:
        bot.reply_to(message, "Usage: /broadcast <message>")
        return
    data = load_data()
    sent = 0
    for uid in data["users"]:
        try:
            bot.send_message(uid, text)
            sent += 1
        except Exception:
            pass
    bot.reply_to(message, f"Sent to {sent} users.")


if __name__ == "__main__":
    print("Bot is running... press Ctrl+C to stop.")
    while True:
        try:
            bot.infinity_polling(timeout=60, long_polling_timeout=60)
        except Exception as e:
            print(f"Polling error: {e}; restarting in 5s...")
            time.sleep(5)
