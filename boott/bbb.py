"""
Telegram Bot барои омӯзиши забони англисӣ
------------------------------------------
Ин бот ба корбар калимаи русӣ/тоҷикиро нишон медиҳад
ва аз байни 4 вариант тарҷумаи дурустро интихоб кардан мехоҳад.

Насб кардан:
    pip install python-telegram-bot

Токен гирифтан:
    1. Дар Telegram @BotFather-ро кушоед
    2. /newbot фиристед ва номи bot-ро диҳед
    3. Токенеро, ки медиҳад, дар поён ҷойгузор кунед
"""

import random
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

logging.basicConfig(level=logging.INFO)

TOKEN = "8945699093:AAGymZKhZUlVcTsDJZ91B19hNQO8XBzILWo"  # аз @BotFather гиред

# ---------- Луғати калимаҳо ----------
# Ҳар унсур: (калима бо забони омӯхташаванда, тарҷумаи дуруст)
WORDS = [
    ("apple", "себ"),
    ("book", "китоб"),
    ("water", "об"),
    ("house", "хона"),
    ("friend", "дӯст"),
    ("sun", "офтоб"),
    ("teacher", "муаллим"),
    ("school", "мактаб"),
]

# Хотираи бали ҳар корбар (оддӣ, дар RAM)
user_scores = {}


def make_question():
    """Як савол месозад: калима + 4 вариант (1 дуруст + 3 хато)"""
    word, correct = random.choice(WORDS)
    options = [correct]
    while len(options) < 4:
        _, wrong = random.choice(WORDS)
        if wrong not in options:
            options.append(wrong)
    random.shuffle(options)
    return word, correct, options


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_scores[user_id] = 0
    await update.message.reply_text(
        "Салом! 👋 Ман боти омӯзиши забон ҳастам.\n"
        "Барои сар кардани тест /quiz-ро занед."
    )


async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    word, correct, options = make_question()
    context.user_data["correct"] = correct

    keyboard = [
        [InlineKeyboardButton(opt, callback_data=opt)] for opt in options
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        f"Калимаи '{word}' чӣ маъно дорад?",
        reply_markup=reply_markup,
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    chosen = query.data
    correct = context.user_data.get("correct")

    if chosen == correct:
        user_scores[user_id] = user_scores.get(user_id, 0) + 1
        text = f"✅ Дуруст! Балли шумо: {user_scores[user_id]}"
    else:
        text = f"❌ Нодуруст. Ҷавоби дуруст: {correct}"

    await query.edit_message_text(text=text)

    # саволи навбатӣ
    word, correct, options = make_question()
    context.user_data["correct"] = correct
    keyboard = [
        [InlineKeyboardButton(opt, callback_data=opt)] for opt in options
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.message.reply_text(
        f"Саволи навбатӣ: '{word}' чӣ маъно дорад?",
        reply_markup=reply_markup,
    )


async def score(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    s = user_scores.get(user_id, 0)
    await update.message.reply_text(f"Балли ҳозираи шумо: {s}")


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("quiz", quiz))
    app.add_handler(CommandHandler("score", score))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("Bot кор карда истодааст...")
    app.run_polling()


if __name__ == "__main__":
    main()