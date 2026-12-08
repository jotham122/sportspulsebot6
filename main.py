import os
import logging
import httpx
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Setup logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Get token from Railway Environment Variables
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a message when the command /start is issued."""
    user = update.effective_user
    await update.message.reply_html(
        rf"Hi {user.mention_html()}! ⚽ Welcome to <b>SportPulse</b>." "\n\n"
        "I am your active sports companion. Feel the Game!" "\n\n"
        "<b>Available Commands:</b>" "\n"
        "/live - Get current live scores (Simulated for demo)" "\n"
        "/news - Latest sports headlines" "\n"
        "/fixtures - Upcoming matches" "\n"
        "/help - Show this message again"
    )

async def live_scores(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Simulates fetching live scores. 
    In a real scenario, you would integrate an API like ESPN or RapidAPI here.
    """
    # Simulated data to ensure the bot is interactive and functional (Ad Policy requirement)
    await update.message.reply_text(
        "⚽ **Live Scores (Simulation)**\n\n"
        "🟢 **Premier League**\n"
        "Arsenal 2 - 1 Chelsea (78')\n\n"
        "🟢 **NBA**\n"
        "Lakers 98 - 102 Warriors (Q4 - 2:30)\n\n"
        "🟢 **NFL**\n"
        "Chiefs 21 - 17 Ravens (Q3)\n\n"
        "*Data is currently simulated for demonstration.*"
    )

async def sports_news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Provides sports news headlines."""
    await update.message.reply_text(
        "📰 **SportPulse News**\n\n"
        "1. Transfer Window: Star striker hints at move.\n"
        "2. NBA: Record-breaking performance last night.\n"
        "3. Formula 1: Upcoming Grand Prix preview.\n\n"
        "*Stay tuned for more updates.*"
    )

async def fixtures(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Provides upcoming fixtures."""
    await update.message.reply_text(
        "📅 **Upcoming Fixtures**\n\n"
        "⚽ **Champions League**\n"
        "Real Madrid vs Man City - Tue 20:00\n\n"
        "🏀 **NBA**\n"
        "Celtics vs Heat - Wed 19:30\n\n"
        "*All times are local.*"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Commands:\n"
        "/start - Welcome message\n"
        "/live - Live scores\n"
        "/news - Sports news\n"
        "/fixtures - Upcoming fixtures"
    )

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logger.error(msg="Exception while handling an update:", exc_info=context.error)

def main():
    # Check if token exists (Ad policy requires functional bots, not dead ones)
    if not TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN is missing. Please set it in Railway variables.")
        return

    # Build the Application
    application = Application.builder().token(TOKEN).build()

    # Add Handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("live", live_scores))
    application.add_handler(CommandHandler("news", sports_news))
    application.add_handler(CommandHandler("fixtures", fixtures))

    # Log errors
    application.add_error_handler(error_handler)

    # Run the bot (Polling for simplicity on Railway)
    logger.info("SportPulse Bot is starting...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
