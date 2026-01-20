PY=python

up:
	docker compose up --build

down:
	docker compose down

logs:
	docker compose logs -f

test:
	$(PY) -m pytest -q

lint:
	$(PY) -m ruff check .

fmt:
	$(PY) -m ruff format .
