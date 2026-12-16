# LogIn Web App

A Django learning project that demonstrates account registration, login, and profile management. Authenticated users can view and update a profile containing a short bio and country. The project uses Django authentication, PostgreSQL, and Django Axes for login-attempt protection.

This repository is an educational project, not a production-ready identity service.

## Requirements

- Python 3.13 (the version declared in `Pipfile`)
- Pipenv
- PostgreSQL

## Local setup

1. Clone the repository and enter its directory:

   ```bash
   git clone https://github.com/HuzaifaMohammed00/LogIn-webapp.git
   cd LogIn-webapp
   ```

2. Install Pipenv if it is not already available, then install the project dependencies:

   ```bash
   python -m pip install pipenv
   pipenv install
   ```

3. Create a PostgreSQL database and user, then create a `.env` file in the project root:

   ```dotenv
   SECRET_KEY=replace-with-a-long-random-secret
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=login_webapp
   DB_USER=your_database_user
   DB_PASSWORD=your_database_password
   ALLOWED_HOSTS=127.0.0.1,localhost
   ```

   `ADMIN_URL` is optional and defaults to `ADMIN/`. Do not commit `.env` or real credentials.

4. Apply migrations and create an administrator account:

   ```bash
   pipenv run python manage.py migrate
   pipenv run python manage.py createsuperuser
   ```

5. Start the development server:

   ```bash
   pipenv run python manage.py runserver
   ```

Open `http://127.0.0.1:8000/` to use the login page. Registration is available at `/signup/`; after signing in, use the profile page to view or edit profile details.

## Main components

- `signup/` — account and profile models, forms, and views
- `templates/` — login, registration, and profile pages
- `LogIn/` — Django project settings and URL configuration

## Production note

Do not deploy the development setup as-is. Review Django's deployment checklist, configure HTTPS and secure cookie settings, protect secrets, and validate the database and host configuration before exposing an application publicly.
