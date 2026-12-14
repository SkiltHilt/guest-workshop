# Guestbook API

Небольшая гостевая книга на FastAPI и PostgreSQL. Проект упакован через `uv`,
Docker Compose и публикует контейнерные образы в GitHub Container Registry (GHCR).

## API

| Метод | Путь | Назначение |
|---|---|---|
| `GET` | `/` | Приветствие |
| `GET` | `/health` | Проверка работоспособности |
| `GET` | `/messages` | Список сообщений, новые сверху |
| `POST` | `/messages` | Добавить сообщение |

Пример запроса:

```bash
curl -X POST http://localhost:8000/messages \
  -H 'Content-Type: application/json' \
  -d '{"author":"Ada","text":"Hello!"}'
```

## Локальный запуск

Требуются Docker и Docker Compose.

```bash
cp .env.example .env
# Укажи в .env собственный длинный DB_PASSWORD
docker compose up --build -d
docker compose ps
curl http://localhost:8000/health
```

Приложение подключается к PostgreSQL по адресу `db:5432` — имени сервиса
в Compose, а не `localhost`. Данные БД хранятся в именованном томе `pgdata`.

Остановка без удаления данных:

```bash
docker compose down
```

Для повторного запуска:

```bash
docker compose up -d
```

## Проверки

```bash
uv sync --frozen
uv pip install --python .venv/bin/python pytest ruff
.venv/bin/ruff check .
DB_PASSWORD=test-password .venv/bin/pytest -q
```

GitHub Actions автоматически запускает Ruff и pytest при push и pull request.

## CI/CD и релизы

- При push в `main` после успешных проверок образ публикуется в GHCR с тегом `latest`.
- При push тега формата `vX.Y.Z` публикуется версия образа, например `0.2.0`.
- Публикация выполняется только после успешного CI job.

Пример релиза:

```bash
git tag v0.2.0
git push origin v0.2.0
```

Образ будет доступен как `ghcr.io/OWNER/guest-workshop:0.2.0`.
`OWNER` — имя GitHub-пользователя или организации в нижнем регистре.

## Деплой и откат

Для выбора конкретной версии задай `APP_IMAGE` в `.env`:

```dotenv
APP_IMAGE=ghcr.io/OWNER/guest-workshop:0.2.0
```

Затем выполни:

```bash
docker compose pull app
docker compose up -d --no-build app
```

Для отката укажи предыдущий стабильный тег (например `0.1.0`) в `APP_IMAGE`
и повтори команды. Подробный сценарий — в [RUNBOOK.md](RUNBOOK.md).

## Принятое инженерное решение

Образ приложения версионируется неизменяемыми semver-тегами, а `latest`
используется только как удобный указатель на сборку из `main`. Это позволяет
откатывать приложение на конкретный известный образ, не пересобирая его.
PostgreSQL хранит данные отдельно в named volume, поэтому пересоздание
контейнера приложения не удаляет гостевые записи.

## Структура

- `main.py` — API и SQL.
- `config.py` — настройки через pydantic-settings.
- `Dockerfile`, `compose.yaml` — сборка и запуск.
- `.github/workflows/` — CI и публикация образа.
- `tests/` — автоматические тесты.
- `CHANGELOG.md` — история изменений.
- `RUNBOOK.md` — эксплуатация, релиз и rollback.
