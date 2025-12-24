\# SignalFlow – From Chaos to Clarity



SignalFlow is a self-organizing operational intelligence system that converts unstructured operational inputs into meaningful, structured insights.



\## Problem Interpretation

Unstructured operational messages (logs, incidents, delays, failures) are treated as "signals" and automatically classified.



\## Features

\- Accepts raw text input

\- Auto classification (category, domain, severity)

\- Stores raw + processed data

\- Analytics endpoint

\- Robust to unknown formats



\## Tech Stack

\- Backend: Django, Django REST Framework

\- Database: SQLite

\- Deployment-ready: Gunicorn



\## How to Run Locally



```bash

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

python manage.py migrate

python manage.py runserver



