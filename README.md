# Quick Zip Bot

A simple Telegram bot that instantly converts any file you send into a zip file.

## Features

- Send any file (photo, video, document, audio) and get it back as a zip
- No commands needed - just send the file!
- Fast and simple

## Setup

### Local Development

1. Clone the repository:
```bash
git clone <your-repo-url>
cd quick-zip-bot
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your bot token:
```
BOT_TOKEN=your_bot_token_here
```

4. Run the bot:
```bash
python src/bot.py
```

### Deploy to Render.com

1. Fork this repository to your GitHub account
2. Go to https://render.com and create a new account
3. Click "New +" and select "Web Service"
4. Connect your GitHub repository
5. Configure:
   - **Name**: quick-zip-bot
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python src/bot.py`
6. Add environment variable:
   - Key: `BOT_TOKEN`
   - Value: Your bot token from @BotFather
7. Click "Create Web Service"

## Getting a Bot Token

1. Open Telegram and search for @BotFather
2. Send `/newbot` command
3. Follow the instructions to create your bot
4. Copy the token provided

## Usage

1. Start a chat with your bot on Telegram
2. Send any file
3. Receive the zipped version instantly!

## License

MIT License
