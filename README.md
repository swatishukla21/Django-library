📚 Django Book Management System

🚀 Project Overview

This is a basic Django web application where users can register, log in, and manage their own books. Each user has a personalized dashboard showing their books.

---

✨ Features

- User Registration & Login
- Add, Edit, Delete Books
- User-specific data (no one can edit others' books)
- Dashboard with "Your Books"
- Pagination support
- Basic Bootstrap UI

---

🛠️ Tech Stack

- Python
- Django
- SQLite
- Bootstrap

---

⚙️ How to Run

1. Clone the repository

2. Navigate to project folder

3. Install dependencies:
   pip install django

4. Run migrations:
   python manage.py makemigrations
   python manage.py migrate

5. Start server:
   python manage.py runserver

6. Open in browser:
   http://127.0.0.1:8000/

---

🔐 Admin Access (optional)

Create superuser:
python manage.py createsuperuser

Then login at:
http://127.0.0.1:8000/admin/

---

📌 Notes

- Each user can only manage their own books
- Database used: SQLite (local)
