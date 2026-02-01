
---

## Setup Instructions

### Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install django djangorestframework pandas django-cors-headers
python manage.py migrate
python manage.py runserver

### Backend runs at:
http://127.0.0.1:8000

### Web Frontend Setup:
cd frontend
npm install
npm start

# Web app runs at:
http://localhost:3000

### Desktop Application Setup (PyQt)
cd desktop
python -m venv venv
venv\Scripts\activate
pip install pyqt5 requests matplotlib pandas
python app.py

