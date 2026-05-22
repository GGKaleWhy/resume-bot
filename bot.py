import asyncio
import logging
import os
from pathlib import Path

from dotenv import load_dotenv
load_dotenv(Path(__file__).parent / ".env")

from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

from tailor import tailor_resume

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
OWNER_CHAT_ID = int(os.environ["OWNER_CHAT_ID"])


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_chat.id != OWNER_CHAT_ID:
        return

    msg = update.message
    text = (msg.text or msg.caption or "").strip()
    if not text:
        return

    status = await msg.reply_text("Vacancy received, tailoring resume... (1-2 min)")

    try:
        loop = asyncio.get_event_loop()
        pdf_path = await loop.run_in_executor(None, tailor_resume, text)
    except Exception as e:
        logger.exception("tailor_resume failed")
        await status.edit_text(f"Error: {e}")
        return

    await status.edit_text("Done! Sending PDF...")
    with open(pdf_path, "rb") as f:
        await msg.reply_document(document=f, filename=pdf_path.name)


def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT | filters.CAPTION, handle_message))
    logger.info("Bot started, polling...")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
