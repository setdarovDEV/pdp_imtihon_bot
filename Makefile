.PHONY: help build up down restart logs shell db-shell clean setup

help:
	@echo "Restaurant Bot - Makefile Commands"
	@echo "=================================="
	@echo ""
	@echo "Setup:"
	@echo "  make setup    - Setup project (copy .env.example to .env)"
	@echo ""
	@echo "Docker Commands:"
	@echo "  make build    - Build Docker images"
	@echo "  make up       - Start all services (bot + database)"
	@echo "  make down     - Stop all services"
	@echo "  make restart  - Restart all services"
	@echo "  make logs     - Show bot logs"
	@echo "  make logs-db  - Show database logs"
	@echo ""
	@echo "Development:"
	@echo "  make shell    - Open shell in bot container"
	@echo "  make db-shell - Open PostgreSQL shell"
	@echo "  make clean    - Remove all containers and volumes"
	@echo ""
	@echo "Quick Start:"
	@echo "  1. make setup"
	@echo "  2. Edit .env file and add your BOT_TOKEN"
	@echo "  3. make up"

setup:
	@if [ ! -f .env ]; then \
		cp .env.example .env; \
		echo "✅ Created .env file from .env.example"; \
		echo "⚠️  Please edit .env and add your BOT_TOKEN from @BotFather"; \
	else \
		echo "⚠️  .env file already exists"; \
	fi

build:
	docker-compose build

up:
	docker-compose up -d
	@echo ""
	@echo "✅ Services started!"
	@echo "📋 View logs: make logs"

up-build:
	docker-compose up -d --build
	@echo ""
	@echo "✅ Services built and started!"
	@echo "📋 View logs: make logs"

down:
	docker-compose down

restart:
	docker-compose restart

logs:
	docker-compose logs -f bot

logs-db:
	docker-compose logs -f db

logs-all:
	docker-compose logs -f

shell:
	docker-compose exec bot /bin/bash

db-shell:
	docker-compose exec db psql -U postgres -d exam_restaurant_db

clean:
	docker-compose down -v --rmi local
	@echo "✅ Cleaned all containers, volumes, and images"

status:
	docker-compose ps
