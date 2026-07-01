import logging
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

# زانیاری ئەمنی
PASSWORD = "$$$$$$$$"
OWNER_USERNAME = "itz_Aran07"

# تۆکنەکەت لە کۆدەکەدا جێگیر کرا
TOKEN = "8988223662:AAGXpaW0vcnjHpRPPfD0PaNx_S67Fg1g43I"

async def start(update, context):
    await update.message.reply_text("ب خێر بێن! فەرموو پاسۆردێ بنێرە بۆ ئەوەی بۆتەکە چالاک ببێت.")

async def handle_message(update, context):
    if update.message.text == PASSWORD:
        await update.message.reply_text("پاسۆرد دروستە! فەرموو، دەتوانیت فەرمانی /ish بەکاربهێنیت.")
    else:
        await update.message.reply_text("پاسۆرد هەڵەیە.")

async def ish_command(update, context):
    await update.message.reply_text("بۆت چالاک بوو. ئامادەیە بۆ پرسیاران.")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ish", ish_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("بۆت دەست پێ کر.")
    app.run_polling()
