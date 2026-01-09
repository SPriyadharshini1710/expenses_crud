**🧾 Expense Tracker – Django Project**

A simple and clean Expense Tracker web application built using Django with HTML & CSS frontend.
This project implements full CRUD operations, expense summary, and Excel export, following modular and clean coding practices.

**📌 Features**

✅ Create, Read, Update, Delete (CRUD) expenses
📊 View expenses in a neat table format 
📈 Category-wise expense summary
📥 Export expenses to Excel
🎨 Clean UI using HTML & CSS
🗄️ Data stored in SQL database (SQLite)
🛠️ Tech Stack

Backend: Python, Django
Frontend: HTML, CSS
Database: SQLite (can be changed to PostgreSQL / MongoDB)
Reports: Excel (openpyxl / pandas)

**📂 Project Structure**🚀 Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/expense-tracker-django.git
cd expense-tracker-django
expenses/
│
├── expenses_pro/          # Django project
│
├── expenses_app/          # Main application
│   ├── migrations/
│   ├── templates/
│   │   └── expenses/
│   │       ├── base.html
│   │       ├── expense_list.html
│   │       ├── expense_form.html
│   ├── static/
│   │   └── expenses/
│   │       └── style.css
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── db.sqlite3
├── manage.py
└── README.md

**🚀 Installation & Setup**

1️⃣ Clone the Repository
git clone https://github.com/SPriyadharshini1710/expenses_crud.git
cd expenses_crud

2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install Dependencies
pip install django openpyxl

4️⃣ Run Migrations
python manage.py makemigrations
python manage.py migrate

5️⃣ Start the Server
python manage.py runserver

Open browser:

http://127.0.0.1:8000/

**📊 Available Pages**
URL	Description
/	Expense List
/create/	Add New Expense
/edit/<id>/	Edit Expense
/delete/<id>/	Delete Expense 
/export-excel/	Download Excel

**👩‍💻 Author**
Priyadharshini S
Full Stack Developer (Python | Django | React)


