# 🍽 Restaurant Menu Bot

Telegram bot for restaurant menu with multilingual support (Uzbek, Russian, English).

## Features

- 🌐 3 languages: O'zbek, Русский, English
- 📂 Categories: Salads, Fast Food, Hot Dishes, Pizza, Drinks, Desserts
- 🍴 Food items with descriptions and prices
- 📞 Contact information
- 💾 PostgreSQL database
- 🐳 Docker Compose deployment

## Quick Start

### 1. Setup

```bash
make setup
```

### 2. Get Bot Token

1. Open Telegram and find [@BotFather](https://t.me/BotFather)
2. Send `/newbot` command
3. Follow instructions to create bot
4. Copy the token and paste it in `.env` file

### 3. Run Bot

```bash
make up
make logs
```

## Makefile Commands

| Command | Description |
|---------|-------------|
| `make setup` | Create .env from .env.example |
| `make up` | Start all services |
| `make down` | Stop all services |
| `make logs` | View bot logs |
| `make restart` | Restart services |
| `make clean` | Remove containers and volumes |
| `make db-shell` | Open PostgreSQL shell |

## Project Structure

```
restaurant_bot/
├── app/
│   ├── database/
│   │   ├── db.py
│   │   └── models.py
│   ├── handlers/
│   │   └── main.py
│   ├── keyboards/
│   │   └── inline.py
│   ├── middlewares/
│   │   └── i18n.py
│   └── config.py
├── locales/
│   ├── uz/messages.json
│   ├── ru/messages.json
│   └── en/messages.json
├── bot.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── Makefile
└── .env.example
```

## Bot Flow

1. User starts bot → Language selection
2. Select language → Main menu (Menu / Contact / Change Language)
3. Menu → Categories list
4. Select category → Foods in category (with prices)
5. Select food → Food details (name, description, price)
6. Back buttons available at every step

## Configuration

Edit `.env` file:

```env
BOT_TOKEN=your_bot_token_here
RESTAURANT_PHONE=+998 90 123 45 67
```

## Tech Stack

- **Bot Framework**: aiogram 3.x
- **Database**: PostgreSQL + SQLAlchemy (async)
- **Containerization**: Docker Compose
- **Languages**: Python 3.11
