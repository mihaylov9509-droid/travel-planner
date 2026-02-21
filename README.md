# Travel Planner – Django Project

## 📌 Overview
Travel Planner is a Django web application for managing destinations, trips, and activities.

The project demonstrates:
- Model relationships (ForeignKey and Many-to-Many through model)
- Form and model validation
- Custom template tags
- Class-Based Views (CBV)
- PostgreSQL integration
- Django Admin configuration

---

## 🏗 Project Structure

Apps:
- common
- destinations
- trips
- activities

Main Models:
- Destination
- Trip (ForeignKey to Destination)
- Activity
- TripActivity (Many-to-Many through model)

---

## 🗄 Database

Database: PostgreSQL  
Driver: psycopg2-binary

---

## ⚙ Setup Instructions

1. Clone the repository

2. Create virtual environment:

```
python -m venv .venv
```

3. Activate environment:

Windows:
```
.venv\Scripts\activate
```

4. Install dependencies:

```
pip install -r requirements.txt
```

5. Configure PostgreSQL database in `settings.py`

6. Apply migrations:

```
python manage.py migrate
```

7. Create superuser:

```
python manage.py createsuperuser
```

8. Run development server:

```
python manage.py runserver
```

---

## ✅ Features

- Full CRUD for Destinations
- Full CRUD for Trips
- Activity listing
- Many-to-Many relationship via TripActivity
- Custom template tag for total trip cost
- Delete confirmation pages
- PostgreSQL database support
- Admin panel integration

---

## 👨‍💻 Author

Georgi Mihaylov