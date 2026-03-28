import threading
import logging
import os
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def main():
    from bot.telegram_bot import build_application
    from webhook.server import run_flask_server, set_bot_app
    from excel.manager import _ensure_workbook_exists

    # Ensure Excel file exists before anything else
    _ensure_workbook_exists()

    # Build the Telegram bot application
    app = build_application()

    # Inject bot app into Flask server (for sending Telegram messages from Flask)
    set_bot_app(app)

    # Start Flask in a daemon thread
    flask_thread = threading.Thread(target=run_flask_server, daemon=True)
    flask_thread.start()
    logger.info("Flask webhook server started in background thread.")

    # Start Telegram bot polling (blocks main thread)
    logger.info("Starting Telegram bot polling...")
    app.run_polling(
        allowed_updates=["message", "callback_query"],
        drop_pending_updates=True,  # Ignore messages sent while bot was offline
    )


if __name__ == "__main__":
    main()
