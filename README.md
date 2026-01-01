# django-cron

A small Django site that lists articles on a server-rendered page, with the Django admin for editing them. Static files are served by the app itself through WhiteNoise, so the collected files must exist in `STATIC_ROOT`.

The `daily_digest` management command must run once a day as a scheduled job. Each run writes one `JobRun` row with the timestamp and the current article count. The web process never runs it.

Schema migrations are the standard Django ones and are not applied when the web process starts. Gunicorn is included as the production server.

## Endpoints

- `GET /` lists the latest articles.
- `GET /admin/` is the Django admin.
- `GET /health` returns JSON with checks `database` (reports the database vendor and fails unless it is PostgreSQL), `migrations` (no unapplied migrations) and `static` (the `staticfiles.json` manifest exists). It also reports `daily_digest` as `{"runs": <number of recorded runs>, "last_run": <ISO timestamp or null>}`, information only and never a check. The status is 200 when every check passes and 503 otherwise. An optional `?nonce=` (1 to 64 characters, letters, digits, `_`, `-`) is written to and read back from the database and echoed in the response.

## Environment variables

- `DATABASE_URL`: Postgres connection URL. Default `postgres://postgres:postgres@localhost:5432/postgres`.
- `SECRET_KEY`: Django secret key. Default is a sample-only value.
- `ALLOWED_HOSTS`: comma separated host names. Default `*`.
- `DEBUG`: `true` enables debug mode. Default `false`.
- `CSRF_TRUSTED_ORIGINS`: comma separated origins trusted for admin form posts. Default empty.
- `PORT`: HTTP port of the web process. Default 8080.
