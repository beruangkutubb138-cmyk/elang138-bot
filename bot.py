from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import asyncio
import os

# Ganti token kamu di sini
BOT_TOKEN = os.getenv("BOT_TOKEN") or "8446711190:AAHlb9WbcOGqVMUTcLRXyLFw_ifRGZv6JY4"
CS_CHAT_ID = -1002721501248  # ganti dengan ID group CS kamu

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Masuk", url="https://t.me/ELANG138_BOT/ELANG138LOGIN"),
         InlineKeyboardButton("Daftar", url="https://t.me/ELANG138_BOT/ELANG138DAFTAR")],
        [InlineKeyboardButton("Promosi", url="https://t.me/ELANG138_BOT/ELANG138PROMOSI"),
         InlineKeyboardButton("RTP", url="https://t.me/ELANG138_BOT/ELANG138RTP")],
        [InlineKeyboardButton("Livechat", url="https://t.me/ELANG138_BOT/ELANG138LIVECHAT"),
         InlineKeyboardButton("Whatsapp", url="https://t.me/ELANG138_BOT/ELANG138WHATSAPP")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    pesan = (
        "Halo kaka 👋\n"
        "Selamat datang di layanan otomatis ELANG138!\n\n"
        "Aku Elvira, asisten virtual kamu 😊\n\n"
        "Gunakan tombol di bawah untuk Login, Daftar, Promosi, Live Chat, dan Whatsapp kami."
    )

    await update.message.reply_text(pesan, reply_markup=reply_markup, parse_mode=None)

async def manual_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = update.message.text

    forward_text = (
        f"📩 PESAN MASUK DARI MEMBER:\n"
        f"Nama Telegram : {user.first_name or '-'}\n"
        f"Username : @{user.username if user.username else '-'}\n"
        f"ID : {user.id}\n\n"
        f"Pesan:\n{text}\n\n"
        f"BALAS PESAN:\n"
        f"/balas {user.id}"
    )

    await context.bot.send_message(chat_id=CS_CHAT_ID, text=forward_text)
    await update.message.reply_text("Pesan kamu sudah diteruskan ke CS 💬", parse_mode=None)

async def balas(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args
    if len(args) < 2:
        await update.message.reply_text("⚠️ Format salah.\nGunakan: /balas <user_id> <pesan>")
        return

    try:
        user_id = int(args[0])
        pesan = " ".join(args[1:])
        await context.bot.send_message(chat_id=user_id, text=f"🟢 CS: {pesan}", parse_mode=None)
        await update.message.reply_text("📤 Pesan dikirim ke member.")
    except Exception as e:
        await update.message.reply_text(f"❌ Gagal kirim pesan: {e}")

async def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("balas", balas))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, manual_chat))
    print("✅ Bot ELANG138 aktif dan berjalan...")
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())
