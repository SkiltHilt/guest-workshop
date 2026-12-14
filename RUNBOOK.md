# Runbook

## Prerequisites

- Docker Engine and Docker Compose plugin.
- Access to the GitHub Container Registry (GHCR) package for this repository.
- A configured `.env` file. Never commit it.

## Local startup

```bash
cp .env.example .env
# Edit .env and set a unique DB_PASSWORD.
docker compose up --build -d
docker compose ps
curl http://localhost:8000/health
```

The database is reachable by the application at `db:5432` on the Compose network.
PostgreSQL data is stored in the named `pgdata` volume.

## Smoke test

```bash
curl -X POST http://localhost:8000/messages \
  -H 'Content-Type: application/json' \
  -d '{"author":"Release check","text":"It works"}'
curl http://localhost:8000/messages
```

To verify persistence, run `docker compose down` (do not add `-v`), then
`docker compose up -d`. The message should still be present.

## Release

1. Merge the tested change into `main`. The publish workflow pushes
   `ghcr.io/OWNER/guest-workshop:latest` after CI passes.
2. Create and push a semantic-version tag, for example:

   ```bash
   git tag v0.2.0
   git push origin v0.2.0
   ```

3. Wait for the `Publish container image` workflow to finish successfully.
4. Confirm the version tag exists in the repository's GitHub Packages page.

Replace `OWNER` with the lowercase GitHub account or organization name.

## Deploy a specific version

Set `APP_IMAGE` in `.env` to the exact image reference:

```dotenv
APP_IMAGE=ghcr.io/OWNER/guest-workshop:0.2.0
```

Then deploy:

```bash
docker compose pull app
docker compose up -d --no-build app
docker compose ps
curl http://localhost:8000/health
```

For a private package, authenticate first with `docker login ghcr.io`.

## Rollback

1. Choose the previous known-good version from GitHub Packages (for example `0.1.0`).
2. Change `APP_IMAGE` in `.env` to that exact tag:

   ```dotenv
   APP_IMAGE=ghcr.io/OWNER/guest-workshop:0.1.0
   ```

3. Pull and recreate only the application container:

   ```bash
   docker compose pull app
   docker compose up -d --no-build app
   ```

4. Verify `/health` and the guestbook endpoints.

Do not run `docker compose down -v`: that deletes the PostgreSQL volume.
This project currently creates its table with `CREATE TABLE IF NOT EXISTS` and
has no destructive schema migrations, so switching application image tags
does not require changing the database volume.

## Troubleshooting

- If Compose reports a missing `DB_PASSWORD`, create `.env` from `.env.example`.
- If the app exits during startup, inspect `docker compose logs app db`.
- If GHCR denies a pull, verify package visibility and authenticate with GHCR.
