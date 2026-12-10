# Student and Course Management System

## 1. Project Overview

The Student and Course Management System is a backend web application developed using Django REST Framework and MySQL.

It manages student records and course information through REST APIs. Admin users can manage students and courses, while student users can view their own details and available courses.

## 2. Technologies Used

- Python
- Django
- Django REST Framework
- MySQL
- PyMySQL
- HTML and CSS (Django REST Framework browsable API)

## 3. Project Structure

```text
StudentCourseManagement/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── __init__.py
│
├── courses/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── students/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── permissions.py
│   └── admin.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## 4. Database Design

### Course Table

| Field | Description |
|---|---|
| course_id | Primary key |
| course_name | Name of the course |
| course_code | Unique course code |
| course_duration | Course duration |

### Student Table

| Field | Description |
|---|---|
| student_id | Primary key |
| student_name | Student name |
| email | Unique email address |
| phone | Contact number |
| user | Linked Django user account (optional) |
| course_id | Foreign key referencing Course |

One course can have multiple students.

## 5. Features

- Add, view, update and delete student records.
- Add, view, update and delete courses.
- Assign students to courses.
- Display course information with student records.
- Filter students according to course ID.
- Validate course existence before assigning students.
- Admin and Student authentication.
- Role-based access control.

## 6. API Endpoints

### Course APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/courses/` | View all courses |
| POST | `/api/courses/` | Add a course (Admin) |
| GET | `/api/courses/1/` | View course details |
| PUT/PATCH | `/api/courses/1/` | Update course (Admin) |
| DELETE | `/api/courses/1/` | Delete course (Admin) |

### Student APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/students/` | View student records |
| POST | `/api/students/` | Add a student (Admin) |
| GET | `/api/students/1/` | View student details |
| PUT/PATCH | `/api/students/1/` | Update student (Admin) |
| DELETE | `/api/students/1/` | Delete student (Admin) |

### Course-wise Filtering

Example:

`/api/students/?course=1`

This endpoint returns students assigned to Course ID 1.

## 7. User Permissions

### Admin
- Can add, view, update and delete courses.
- Can add, view, update and delete students.
- Can manage all student records.

### Student
- Can view their own student details.
- Can view available courses.
- Cannot add, update or delete student records.
- Cannot add, update or delete courses.

## 8. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd StudentCourseManagement
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure MySQL

Create the database:

```sql
CREATE DATABASE student_management;
```

Update the MySQL database settings in `config/settings.py` with your local database username and password.

### Step 5: Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Admin Account

```bash
python manage.py createsuperuser
```

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

Open the following URL:

`http://127.0.0.1:8000/`

## 9. Testing

The following functionality has been tested:

- Admin authentication.
- Student authentication.
- Student CRUD operations.
- Course CRUD permissions.
- Course-wise student filtering.
- Invalid course ID validation.
- Student access restrictions.
- Admin update and delete permissions.
- Student access to their own records.

## 10. Admin Panel

`http://127.0.0.1:8000/admin/`

## 11. API Authentication

`http://127.0.0.1:8000/api-auth/login/`

## 12. Conclusion

The Student and Course Management System provides a simple REST API-based solution for managing student and course information. It uses Django REST Framework, MySQL and role-based authentication to provide secure and organized data management.