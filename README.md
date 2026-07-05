# 🤖 Telegram Echo Bot

A simple Telegram bot built with Python that responds to commands and echoes back messages. Built as a demonstration of bot automation and API integration.

## Features
- Responds to `/start` command with a welcome message
- Echoes back any text message sent to it
- Built using `python-telegram-bot` library
- Runs asynchronously using Python's async/await

## How it works
The bot listens for incoming messages via Telegram's Bot API and responds automatically:
1. `/start` triggers a welcome message
2. Any other text message gets echoed back to the sender

## Usage
1. Install dependencies:

    pip install python-telegram-bot nest_asyncio

2. Set your bot token as an environment variable:

    export TELEGRAM_BOT_TOKEN="your_token_here"

3. Run the bot:

    python bot.py

## Use Cases
- Foundation for customer service auto-reply bots
- Base for FAQ bots for small businesses
- Starting point for more advanced Telegram automation tools

## Author
Built by Youssef — Cybersecurity & Automation student, building practical tools as part of a broader security portfolio.
