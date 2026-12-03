# 🏫 CampusFix
### College Maintenance & Complaint Management System

CampusFix is a web-based complaint management application developed using Django. It provides a centralized platform for students to report college maintenance issues and helps staff and administrators manage, assign, and monitor complaints efficiently.

---

## Features

- Student signup and login
- Role-based access for Students, Staff, and Admin
- Submit campus maintenance complaints
- Unique Complaint ID for submitted complaints
- Complaint status tracking
- Complaint priority management
- Staff assignment
- Complaint status history
- Search complaints by Complaint ID, title, or location
- Staff/Admin dashboard
- Filter complaints by status and priority
- Edit complaint status, priority, and assigned staff
- Password reset functionality
- Django Admin panel for complaint management
- Automatic student profile creation during signup

## Complaint Priorities

Complaints can be assigned one of the following priority levels:

- Low
- Normal
- High
- Urgent

## Complaint Status

Complaints can move through the following stages:

```text
Pending
   ↓
Assigned
   ↓
In Progress
   ↓
Resolved
   ↓
Closed
```

## User Roles

### Student

Students can:

- Create an account
- Login to CampusFix
- Submit complaints
- Receive a unique Complaint ID
- View and track complaints
- Search complaints

### Staff

Staff members can:

- Login to CampusFix
- Access the dashboard
- View complaints
- Filter complaints
- Assign complaints to staff
- Update complaint status
- Change complaint priority
- Add complaint updates

### Admin

Administrators can:

- Manage users and profiles
- Manage complaints
- Manage complaint updates
- Access the Django Admin panel
- Search and filter complaint records

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- SQLite
- Git
- GitHub

## Project Structure

```text
CampusFix/
│
├── campusfix/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── complaints/
│   ├── migrations/
│   ├── static/
│   │   └── complaints/
│   │       └── style.css
│   │
│   ├── templates/
│   │   ├── complaints/
│   │   │   ├── home.html
│   │   │   ├── create_complaint.html
│   │   │   ├── complaint_list.html
│   │   │   ├── complaint_detail.html
│   │   │   ├── dashboard.html
│   │   │   └── edit_complaint.html
│   │   │
│   │   └── registration/
│   │       ├── login.html
│   │       ├── signup.html
│   │       ├── password_reset.html
│   │       ├── password_reset_done.html
│   │       ├── password_reset_confirm.html
│   │       └── password_reset_complete.html
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
│
├── manage.py
└── README.md
```

## System Workflow

```text
Student
   ↓
Signup / Login
   ↓
Submit Complaint
   ↓
Receive Complaint ID
   ↓
Staff/Admin Reviews Complaint
   ↓
Assign Staff
   ↓
Update Complaint Status
   ↓
Student Tracks Complaint
```

## Complaint Management

Each complaint contains important information such as:

- Complaint title
- Description
- Location
- Priority
- Status
- Assigned staff
- Student
- Creation date
- Update history

## Search and Filtering

CampusFix provides complaint search and filtering functionality.

Users can search complaints using:

- Complaint ID
- Complaint title
- Location

Staff/Admin users can filter complaints based on:

- Status
- Priority

## Dashboard

The Staff/Admin dashboard provides an overview of complaints, including:

- Total complaints
- Pending complaints
- In Progress complaints
- Resolved complaints
- Priority-wise complaint counts
- Recent complaints
- Status and priority filters

## Authentication

CampusFix includes an authentication system with:

- User login
- User signup
- Logout
- Password confirmation during signup
- Duplicate username prevention
- Duplicate email prevention
- Password reset functionality
- Role-based access

## Password Reset

The project uses Django's built-in password reset functionality.

For local development and testing, Django's console email backend is used to display password-reset emails in the terminal.

## Django Admin

The Django Admin panel can be used to manage:

- User profiles
- Complaints
- Complaint updates

Administrators can search, filter, and manage complaint records through the admin interface.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/unnatisin26/campusfix.git
```

### 2. Open the project folder

```bash
cd campusfix
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

### 5. Install Django

```bash
python -m pip install django
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Create an admin account

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

The Django Admin panel is available at:

```text
http://127.0.0.1:8000/admin/
```

## 🎯 Project Objective

To make college maintenance reporting more organized, transparent, and efficient by providing a digital platform for complaint submission, assignment, tracking, and management.

## Future Improvements

Possible future improvements include:

- Email notifications for complaint status updates
- Responsive design for mobile devices
- Cloud deployment
- REST API integration
- Complaint analytics and reporting
- Improved user interface
- File/image attachment support for complaints

## 👩‍💻 Developer

**Unnati Singh**

B.Tech – Computer Science and Engineering (AI & ML)

---

⭐ If you find this project interesting, feel free to explore the repository!
