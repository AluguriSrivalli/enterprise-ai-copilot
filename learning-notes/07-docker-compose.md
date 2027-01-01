# Docker Compose

## What it is
Docker Compose defines and manages multiple related containers in a YAML file such as `docker-compose.yml` or `compose.yaml`. The project uses it for the API and PostgreSQL.

## Key concepts
- Service: a component such as `api` or `db`.
- Network: connects services.
- Service DNS: services can usually reach each other using service names.
- Volume: persistent storage.
- Health check: determines whether a service is healthy.
- `depends_on`: startup ordering; health-based conditions can wait for dependency health.

## Commands
```powershell
docker compose ps
docker compose up -d
docker compose up -d --build
docker compose down
docker compose logs
docker compose logs -f api
docker compose logs -f db
docker compose exec db sh
docker compose config
```
`up -d` starts in background; `--build` builds images; `down` stops and removes project containers/network; `logs -f` follows logs; `exec` runs a command in a service; `config` renders resolved configuration.

## Host vs container networking
- Python running on Windows host reaches PostgreSQL via `localhost:5432` if the port is published.
- API running inside Compose reaches PostgreSQL through service hostname `db:5432`.

The hostname differs because `localhost` inside a container refers to that container itself.

## Port mapping
```yaml
services:
  db:
    ports:
      - "5432:5432"
```
Format is `HOST_PORT:CONTAINER_PORT`. This publishes the database port to the host. Other Compose services can communicate over the internal network without host publishing.

## Persistent volumes
```yaml
services:
  db:
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```
`docker compose down` normally preserves named volumes. `docker compose down -v` removes named volumes and can delete database data. Do not use `-v` casually.

## Environment variables
Compose can interpolate `.env` values:
```yaml
environment:
  POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
```
Keep `.env` untracked. Commit `.env.example` with placeholder values only.

## Troubleshooting
- **API cannot connect:** inspect `docker compose ps`, DB logs, health check, URL hostname, credentials, and DB name.
- **Host tests get connection refused:** verify published port mapping, host port availability, and test URL.
- **Port already allocated:** another process may use the host port; identify it or choose a different host port and update host connection settings.
- **Unexpected config:** run `docker compose config`; redact secrets before sharing output.

## Good practices
Use service names for internal networking, health checks for readiness, named volumes for database persistence, and keep secrets out of Git.
