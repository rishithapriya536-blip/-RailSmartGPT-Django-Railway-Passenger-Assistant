# RailSmartGPT — Django Railway Passenger Assistant

A fresh Django project containing passenger registration/login, dashboard, a rule-based natural-language railway assistant, train search, sample PNR enquiry, ticket assistance requests, passenger support, chat history and Django admin management.

## Setup (Windows)
```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo_data
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/ and the admin panel at http://127.0.0.1:8000/admin/.

## Features
- Passenger registration, login and protected dashboard.
- Railway FAQ assistant with natural-language sample route matching; saved chat history.
- Train search by source, destination, train number or name.
- Demonstration PNR enquiry.
- Ticket booking assistance requests and passenger request tracking.
- Passenger support submissions with admin status and response fields.
- Admin management for trains, booking requests, support enquiries and chat records.
- Responsive Bootstrap interface.

## Important integration boundary
The included train schedules, fares and PNRs are **demonstration records**. The chatbot uses intent/keyword rules and local data; it is not a hosted large language model. Ticket assistance only stores a request: it does not reserve a seat, take payment or issue a ticket. Live train location/delay, verified schedules, seat availability, live PNR and real ticket booking require authorized railway/provider APIs and credentials. Never present local demo data as live railway information.

## Production checklist
Set `DEBUG=False`, use a strong environment-based `SECRET_KEY`, configure `ALLOWED_HOSTS`, HTTPS, secure cookies, a production database, backups, logging, rate limiting and provider API credentials. Review privacy and retention rules before storing passenger contact information.

## Connect the AI chatbot to Google Gemini

1. Activate the virtual environment and run `pip install -r requirements.txt`.
2. Copy `.env.example` to `.env` in the project root (beside `manage.py`).
3. Put your secret key in `.env` as `GEMINI_API_KEY=your_key_here`.
4. Keep `.env` private; it is excluded by `.gitignore`.
5. Restart Django with `python manage.py runserver`.

The chatbot uses the official Google Gen AI Python SDK. Set `GEMINI_MODEL` in `.env` to a Gemini model available to your API key. This does not provide live railway schedules, live
PNR data, seat inventory, ticket issuance or payment processing; those require
separate authorized railway integrations. API usage may incur charges.
