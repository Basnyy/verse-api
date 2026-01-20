# Verse API (FastAPI)

A small REST API built with **FastAPI** that searches Bible verses by predefined topics and allows saving results as **favorites** (persisted locally in a JSON file, no database).

It uses the upstream Bible API:
`https://bible-api.deno.dev/api/read/{version}/search?q=...`

## Features
- Search verses by topic (only these):
  - `soul`
  - `election`
  - `baptism`
  - `holy supper`
  - `clothing`
- Default Bible version: **RV1960**
- Optional Bible version: **NVI**
- Favorites CRUD (create/list/delete)
- Favorites persisted in `data/favorites.json`
- Dockerized + `Makefile` commands

## Requirements
- Docker + Docker Compose
- (Optional) Python 3.13 (for running locally)

## Quick start (Docker)
```bash
make up

