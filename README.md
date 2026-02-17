# SMS.CORE | AI SaaS Student Management Portal

A futuristic, high-performance Student Management System (SMS) built with **Django**, **MySQL**, and **MongoDB**. This project features a premium "AI SaaS" aesthetic with a dark-themed, glassmorphism-based UI, real-time analytics, and a robust data matrix for managing student achievements.

## 🚀 Key Features

- **Futuristic UI/UX**: Premium dark theme with neon purple accents, glassmorphism cards, and smooth animations.
- **Intelligence Hub (Dashboard)**: Real-time analytics with **Chart.js**, featuring student distribution and achievement protocols.
- **Hybrid Database Architecture**: 
  - **MySQL**: Handles core relational data (Students, Registrations).
  - **MongoDB**: Optimized for unstructured achievement protocols and metadata.
- **Achievement Protocol**: A dedicated matrix for tracking, verifying, and managing student achievements with proof verification.
- **Secure Access**: Django-based authentication system for administrative control.
- **Fully Responsive**: Optimized for both high-end desktops and mobile viewports.

## 🛠️ Tech Stack

- **Backend**: Python 3.x, Django 5.x/6.x
- **Databases**: MySQL (Primary), MongoDB (Achievement protocols)
- **Frontend**: Bootstrap 5, Chart.js, Google Fonts (Poppins & Inter)
- **Design**: CSS3 (Glassmorphism, Neon Glow effects, Transitions)

## 📦 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/student-mgmt.git
cd student-mgmt
```

### 2. Configure Databases
Ensure **MySQL** and **MongoDB** are installed and running on your system. Update the `DATABASES` and MongoDB connection settings in `student_mgmt/settings.py` if necessary.

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Run the Server
```bash
python manage.py runserver
```

## 📊 Sample Data (Optional)
To quickly populate the matrix with 30+ students (Indian-origin names) for testing, run:
```bash
python populate_students.py
```

## 📜 License
This project is for educational purposes only.

---
*Developed as a Full Stack Web Development (FSWD) ESE Project.*
