IMAGE_NAME = flask-app
ENV_FILE ?= $(shell if [ -f .env ]; then echo .env; else echo .env.example; fi)
COMPOSE = ENV_FILE=$(ENV_FILE) docker compose -f compose.yml -f compose.dev.yml
COMPOSE_PROD = ENV_FILE=$(ENV_FILE) docker compose -f compose.yml -f compose.prod.yml

# Local development
dev:
	$(COMPOSE) up --build flask-app

build:
	docker build -t $(IMAGE_NAME) .

run:
	$(COMPOSE) up --build flask-app

test:
	$(COMPOSE) run --rm test

typecheck:
	mypy app tests

down:
	$(COMPOSE) down --remove-orphans

shell:
	$(COMPOSE) run --rm --service-ports flask-app /bin/sh

# Production
prod-start:
	$(COMPOSE_PROD) up -d flask-app

prod-stop:
	$(COMPOSE_PROD) stop flask-app

prod-restart:
	$(COMPOSE_PROD) restart flask-app

.PHONY: dev build run test typecheck down shell prod-start prod-stop prod-restart
