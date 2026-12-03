# Roma Rent Car

A car rental website built with **Django**. Visitors can browse cars, filter them by category and book a car for selected dates. The admin manages cars and bookings in the Django admin panel.

## Features

- Car list loaded from the database
- Filter by category (Economy, SUV, Luxury, Electric)
- Car detail page
- Booking form:
  - pick-up date cannot be in the past
  - return date must be after pick-up date
  - a car cannot be booked twice for the same dates
  - total price = days × price per day
- Django admin for cars and bookings (filters, search)
- `seed_cars` command to add demo cars
- Tests for pages and booking rules

## Tech

Python, Django, SQLite, Tailwind CSS (CDN)

## How to run

```bash
git clone https://github.com/ochiloff-ai/roma-rent-car.git
cd roma-rent-car
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt

cd roma_rent_car
python manage.py migrate
python manage.py seed_cars       # adds 5 demo cars
python manage.py createsuperuser # for the admin panel
python manage.py runserver
```

Open http://127.0.0.1:8000 for the site and http://127.0.0.1:8000/admin for the admin panel.

## Run tests

```bash
cd roma_rent_car
python manage.py test
```

## Project structure

```
roma_rent_car/
  roma_rent_car/        settings and main urls
  roma_app/
    models.py           Car, Booking
    forms.py            BookingForm (date checks)
    views.py            home, car_detail
    templates/          index.html, car_detail.html
    management/commands/seed_cars.py
    tests.py
```

## What I want to add next

- User accounts so customers can see their bookings
- Email or Telegram notification when a car is booked
- Deploy online
