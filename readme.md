# Felines Reborn

## Overview
Felines Reborn is a custom MMORPG web platform built to support a classic Lineage II experience with modern features.
The project is created by a player, for players, focusing on stability, usability, and long-term development.

It includes a news system, roadmap management, user accounts, and server configuration presentation

## Features
- **News**: Latest updates and announcements
- **Roadmap**: Development timeline and planned features
- **User Management**: Registration, authentication, and role system
- **Server Info**: Display of server settings

## Tech Stack
- Python 3.x
- Django
- SQLite (development)
- PostgreSQL (production-ready)
- Gunicorn

WhiteNoise

## Installation(Development)
```bash
git clone https://github.com/W1llsonns/Felines-Reborn.git
cd Felines-Reborn

python -m venv venv

# Windows
venv\Scripts\activate

# Linux / Mac
# source venv/bin/activate

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
```

The app will be available at:

```bash
http://127.0.0.1:8000/
```

Create Superuser (Admin Access)
```bash
python manage.py createsuperuser
```

```bash
http://127.0.0.1:8000/admin/
```
## Production (Example for Render)
Gunicorn start command:
```bash
gunicorn FelinesReborn.wsgi:application --bind 0.0.0.0:$PORT
```

Make sure environment variables are configured:
- SECRET_KEY
- DEBUG=0
- DATABASE_URL
- ALLOWED_HOSTS

## Usage
Run development server:
```bash
python manage.py runserver
```

## License
MIT License

## Contact
For questions or collaboration proposals, please open an issue on GitHub.