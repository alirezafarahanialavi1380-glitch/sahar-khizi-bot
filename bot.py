from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import datetime

TOKEN = "1990386979:AAGk1ZgNmxGuKjrsFjwsREP0--160rbAHPE"

START_HOUR = 5
END_HOUR = 6

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌅 به چالش سحرخیزی خوش اومدی!\n\n"
        "⏰ ساعت چالش: ۵ تا ۶ صبح\n"
        "✍️ برای ثبت حضور دستور /checkin رو بزن"
    )

async def checkin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.datetime.now()
    if START_HOUR <= now.hour < END_HOUR:
        time_str = now.strftime("%H:%M:%S")
        await update.message.reply_text(
            f"✅ حضورت ثبت شد!\n"
            f"⏱ ساعت ثبت: {time_str}\n"
            f"🔥 آفرین سحرخیز!"
        )
    else:
        await update.message.reply_text(
            "❌ خارج از ساعت چالش هستی!\n"
            "⏰ فقط بین ۵ تا ۶ صبح می‌تونی ثبت کنی."
        )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("checkin", checkin))

app.run_polling()
