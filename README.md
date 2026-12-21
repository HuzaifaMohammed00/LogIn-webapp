# LogIn Web Application System
A personal learning project: **a user management system** built with Django
and PostgreSQL, created to understand how authentication works behind
the scenes and how common web vulnerabilities in login systems are
found and fixed.

The project includes registration, login, logout, and user profiles,
and was reviewed from a security perspective after it was built.
## Credits
- Backend logic, security review, and configuration: my own work
- Frontend styling (CSS): AI-assisted and adapted from web resources

you can try v1 online on a free host <a href="https://huzaifamohammed.pythonanywhere.com/">login system</a>

## Features
- User registration with email, username, and password validation.
- Secure login and POST-only logout.
- User profile with editable bio and country.
- Brute-force protection: lockout after 5 failed login attempts (django-axes).
- Case-insensitive unique emails.
- Custom 404 and lockout pages.
- PostgreSQL database with environment-based configuration.
- Password reset by email (signed, expiring links)
- Email verification before account activation



## Tech Stack:
- Django Framework
- PostgreSQL 
- django-axes
- whitenoise
- python-dotenv
- psycopg2

### Login page
<p align="center">
  <img src="screanshots/login.jpg" width="350" alt="Login page">
</p>
### SignUp page
<p align="center">
  <img src="screanshots/signup.jpg" width="350" alt="Sign up page">
</p>

### Profile page
<p align="center">
  <img src="screanshots/user.png" width="350" alt="Profile page">
</p>

## Security Notes
- Passwords are hashed by Django's built-in authentication system
- CSRF protection on all forms; logout is POST-only
- Brute-force protection with django-axes (lockout after 5 failed attempts)
- Case-insensitive unique emails (form validation + database constraint)
- Secrets and database credentials loaded from environment variables
- Custom admin URL via environment variable

## Known Limitations
- No email verification yet
- No password reset yet
- No rate limiting on registration
- Planned for v2.0
- Emails are printed to the console by default; set SMTP variables in .env to send real emails
- No "resend verification link" yet
- No rate limiting on registration and password reset

## Disclaimer
This project is for educational purposes. Do not use it in production
without a full security review.

## What I Learned
- How Django authentication, sessions, and password hashing work
- Reviewing my own code for vulnerabilities (brute force,
  user enumeration, host header injection, and more)
- Configuring secrets and environment variables safely

## How to Use it 
<p>Here there ara all what you need to install this project local</p>
<a href="/Installations.md"> Instructions
