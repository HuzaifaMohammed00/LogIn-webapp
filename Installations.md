## Installation
1. Clone the repository
   git clone https://github.com/HuzaifaMohammed00/Login-webapp.git
2. Create and activate a virtual environment
3. Install dependencies:
   pip install -r requirements.txt
4. Copy `.env.example` to `.env` and fill in your values
5. python manage.py collectstatic
6. Run migrations and start the server:
   python manage.py migrate
   python manage.py runserver

## Version History
- v1.0: Register, login, logout, profile, brute-force protection
- v2.0 (planned): Email verification, password reset, registration rate limiting