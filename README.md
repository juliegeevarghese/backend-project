# Backend Project

This project is a Flask backend for managing business owner deadlines.


## Setup

- Install Python 3.x
- Create and activate a virtual environment:

  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

- Install dependencies:

  ```bash
  pip install -r requirements.txt
  ```

- Run the app:

  ```bash
  python run.py
  ```


## Environment variables

- Copy `.env.example` to `.env`:

  ```bash
  cp .env.example .env
  ```

- Open `.env` and fill in real values for each variable.
- Do **not** commit `.env` (it is already in `.gitignore`).


## Database migrations

This project is designed to use Flask-Migrate / Alembic for database schema changes, but the `flask db` commands are not wired up yet in this version.

A typical workflow (once Flask-Migrate is configured) would be:

- Initialize migrations (first time only):

  ```bash
  flask db init
  ```

- Generate a new migration after you change models:

  ```bash
  flask db migrate -m "describe your change"
  ```

- Apply migrations:

  ```bash
  flask db upgrade
  ```