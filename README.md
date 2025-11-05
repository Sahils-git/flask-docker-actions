# Flask Docker + GitHub Actions App

This Flask app displays environment variables from a Docker container.

## Routes
- `/` → Displays `APP_MESSAGE`
- `/health` → Displays JSON with `APP_HEALTH`

## Run locally
1. Copy `.env.example` → `.env`
2. Run:
   ```bash
   docker compose up --build
