import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)

from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)

# تنظیمات
TOKEN = os.getenv("BOT_TOKEN")

SITE_URL = "https://nadarzadafaraz-glitch.github.io/AquaSmart/"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)


# صفحه اصلی ربات
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [
            InlineKeyboardButton(
                "🌐 ورود به سایت AquaSmart",
                url=SITE_URL
            )
        ],
        [
            InlineKeyboardButton(
                "💧 راهنمای ربات",
                callback_data="help"
            )
        ]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "سلام! به ربات هوشمند AquaSmart خوش آمدی 💧\n\n"
        "اینجا می‌تونی به سامانه مدیریت هوشمند منابع آب دسترسی داشته باشی.\n\n"
        "برای ورود به سایت، دکمه زیر رو انتخاب کن.",
        reply_markup=reply_markup
    )


# راهنمای ربات
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "💧 راهنمای AquaSmart\n\n"
        "🌐 ورود به سایت: /site\n"
        "ℹ️ راهنما: /help\n\n"
        "هدف AquaSmart کمک به مدیریت بهتر مصرف آب است."
    )


# دکمه ورود به سایت
async def site(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [
            InlineKeyboardButton(
                "🌐 باز کردن سایت",
                url=SITE_URL
            )
        ]
    ]

    await update.message.reply_text(
        "برای ورود به سامانه روی دکمه زیر بزن:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# پاسخ به دکمه راهنما
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    if query.data == "help":
        await query.message.reply_text(
            "💧 AquaSmart سامانه مدیریت هوشمند منابع آب است.\n\n"
            "برای استفاده از امکانات سامانه وارد سایت شو:\n"
            "/site"
        )


# پاسخ به پیام کاربران
async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "پیامت دریافت شد 💧\n\n"
        "برای استفاده از سامانه AquaSmart از دستور /site استفاده کن."
    )


# اجرای ربات
def main():

    if not TOKEN:
        raise RuntimeError("BOT_TOKEN تنظیم نشده است!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("site", site))

    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler)
    )

    print("AquaSmart Bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()
