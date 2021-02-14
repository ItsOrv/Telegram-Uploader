# Telegram File Uploader Bot

A powerful Telegram bot for managing file uploads in groups with advanced admin controls and file management features.

## Features
- File upload management with size and type restrictions
- Multi-level user management (Super Admin, Admin, Users)
- Group-based file sharing
- Automatic file validation and filtering
- Rate limiting and quota management
- Detailed logging and monitoring

## Prerequisites
- Python 3.8+
- MySQL Server
- Telegram Bot Token (from @BotFather)
- Telegram API credentials (api_id and api_hash)

## Setup Instructions

1. Clone the repository:
```bash
3. Copy `.env.example` to `.env` and fill in your credentials
4. Run: `python main.py`

## Environment Variables
- `API_ID` - Telegram API ID
- `API_HASH` - Telegram API Hash
- `BOT_TOKEN` - Bot Token from BotFather
- `SUPER_ADMIN_ID` - Your Telegram user ID
