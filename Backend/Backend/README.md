# 🎓 Intern Dashboard – Full Stack Mini Project

A simple full stack intern portal built using Django. It consists of a login page, intern dashboard, and leaderboard. It’s designed for demo and learning purposes.

---

## 📸 Screenshots

| Login Page | Dashboard Page | Leaderboard Page |
|------------|----------------|------------------|
| ![Login](Screenshots/interndashboardss.png) | ![Dashboard](screenshots/dashboard_page.png) | ![Leaderboard](screenshots/leaderboard_page.png) |

---

## ⚙️ Tech Stack

- **Backend**: Django (Python)
- **Frontend**: HTML, CSS (Django Templates)
- **Database**: SQLite (Django default)

---

## 🚀 Features

- 🔐 Intern Login (dummy login without auth check)
- 📄 Dashboard showing intern details:
  - Name
  - Referral Code
  - Total Donations
  - Rewards
- 🏆 Leaderboard displaying all interns ranked by total donations

---

## 📂 Project Structure

intern-portal/
│
├── backend/ # Django project folder
│ ├── manage.py
│ ├── intern_app/ # Django app for logic
│ └── backend_project/ # Django project settings
│
├── templates/ # HTML templates
│ ├── login.html
│ ├── intern.html
│ └── leaderboard.html
│
├── static/ # CSS files
│ └── style.css
│
├── screenshots/ # Project UI screenshots
│ ├── login_page.png
│ ├── dashboard_page.png
│ └── leaderboard_page.png
│
├── requirements.txt
└── README.md


---

## 🛠️ Setup Instructions

### 1. Clone the Repository

git clone https://github.com/your-username/intern-portal.git
cd intern-portal

### 2. Create Virtual Environment
python -m venv venv

### 3. Install Dependencies
pip install -r requirements.txt

### 4. Run Migrations
python manage.py makemigrations
python manage.py migrate

### 5. Run the Server
python manage.py runserver
Open your browser and go to http://127.0.0.1:8000/

### 🧪 Dummy Login Instruction
The login form accepts any name and password.
After submission, dummy data is passed to the dashboard.
You can view:
    -Dashboard of one intern
    -Full Leaderboard

### ✨ Sample Dummy Data
Interns used in the leaderboard (hardcoded for testing):

Ravi – ₹1000 – Bronze

Neha – ₹2500 – Silver

Amit – ₹4500 – Gold

### 🙋 Author
Avinash Satalkar
GitHub: https://github.com/Aviii-24
LinkedIn: https://www.linkedin.com/in/avinash-satalkar-10a934230/
