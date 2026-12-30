# StayFinder

A Django web application for browsing PG (Paying Guest) listings with details and a yearly rent calculator.

## Live Demo

**[Open StayFinder Live](https://stayfinder-project-uzeq.onrender.com)**

- Home: [https://stayfinder-project-uzeq.onrender.com/](https://stayfinder-project-uzeq.onrender.com/)
- PG Listings: [https://stayfinder-project-uzeq.onrender.com/pgs/](https://stayfinder-project-uzeq.onrender.com/pgs/)
- PG Detail Example: [https://stayfinder-project-uzeq.onrender.com/pgs/1/](https://stayfinder-project-uzeq.onrender.com/pgs/1/)

## Features

- Browse available PG listings with area and monthly rent
- Highlights higher-rent PGs (monthly rent above ₹8,000)
- Individual PG detail pages with an interactive yearly rent calculator

## Run Locally

```bash
pip install -r requirements.txt
python manage.py runserver
```

*(On Windows with the Python launcher, use `py -m pip install -r requirements.txt` and `py manage.py runserver`.)*

Then open `http://127.0.0.1:8000/`.

## Deployment (Render)

- **Build Command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput`
- **Start Command:** `gunicorn stayfinder_project.wsgi:application`
