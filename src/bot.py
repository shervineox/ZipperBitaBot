import os
import logging
from pathlib import Path
from shutil import rmtree
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

from utils import add_to_zip

load_dotenv()

BOT_TOKEN = os.environ['BOT_TOKEN']
STORAGE = Path('./files/')

logging.basicConfig(
    format='[%(levelname)s/%(asctime)s] %(name)s: %(message)s',
    level=logging.INFO,
    handlers=[logging.StreamHandler()]
)

logger = logging.getLogger(__name__)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a message when the command /start is issued."""
    await update.message.reply_text(
        'Welcome to Quick Zip Bot!\n\n'
        'Just send me any file and I\'ll convert it to a zip file instantly!'
    )


async def handle_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Receives a file and immediately converts it to zip."""
    user_id = update.effective_user.id
    
    # Get the file
    file_obj = None
    file_name = None
    
    if update.message.document:
        file_obj = update.message.document
        file_name = file_obj.file_name
    elif update.message.photo:
        file_obj = update.message.photo[-1]  # Get largest photo
        file_name = f'photo_{file_obj.file_id}.jpg'
    elif update.message.video:
        file_obj = update.message.video
        file_name = file_obj.file_name or f'video_{file_obj.file_id}.mp4'
    elif update.message.audio:
        file_obj = update.message.audio
        file_name = file_obj.file_name or f'audio_{file_obj.file_id}.mp3'
    elif update.message.voice:
        file_obj = update.message.voice
        file_name = f'voice_{file_obj.file_id}.ogg'
    
    if not file_obj:
        return
    
    await update.message.reply_text('Creating zip file...')
    
    try:
        # Create user directory
        user_dir = STORAGE / str(user_id)
        user_dir.mkdir(parents=True, exist_ok=True)
        
        # Get base filename without extension
        base_name = Path(file_name).stem if file_name else 'file'
        zip_name = f'{base_name}.zip'
        zip_path = user_dir / zip_name
        
        # Download file
        file_path = user_dir / file_name
        telegram_file = await context.bot.get_file(file_obj.file_id)
        await telegram_file.download_to_drive(file_path)
        
        # Add to zip
        add_to_zip(zip_path, file_path)
        
        # Send the zip file
        await update.message.reply_document(
            document=open(zip_path, 'rb'),
            filename=zip_name,
            caption='Done!'
        )
        
        # Cleanup
        rmtree(user_dir)
        
    except Exception as e:
        logger.error(f'Error creating zip: {e}')
        await update.message.reply_text(f'Error creating zip file: {str(e)}')
        if user_dir.exists():
            rmtree(user_dir)


def main():
    """Start the bot."""
    # Create the Application
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Register handlers
    application.add_handler(CommandHandler("start", start_command))
    
    # Handle files - automatically convert to zip
    application.add_handler(MessageHandler(
        filters.Document.ALL | filters.PHOTO | filters.VIDEO | filters.AUDIO | filters.VOICE,
        handle_file
    ))
    
    # Start the bot
    logger.info('Bot started!')
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
