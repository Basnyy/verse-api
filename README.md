# Verse Topics API (FastAPI)

API REST para buscar versículos por topic (soul, election, baptism, holy supper, clothing) usando el upstream:
`https://bible-api.deno.dev/api/read/{version}/search?q=...`

## Requisitos
- Docker + Docker Compose
- (opcional) Python 3.13

## Levantar con Docker
```bash
make up

# verse-api
