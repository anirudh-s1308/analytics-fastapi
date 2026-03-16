# Analytics API

A FastAPI-based analytics API.

## Project Structure
src/
├── api/v1/      # API routes
├── core/        # Config and logging setup
├── db/          # Database connection
├── models/      # Data models
├── services/    # Business logic
└── main.py      # Entry point

## Setup
1. Clone the repo
2. Install dependencies
```bash
    uv sync
```
3. Create `.env` file
```
    LOG_LEVEL=DEBUG
```
4. Run the app
```bash
    uv run main.py
```

## Logging
Logs are saved to `logs/app.log`.
Set `LOG_LEVEL` in `.env` to control verbosity (`DEBUG`, `INFO`, `WARNING`).