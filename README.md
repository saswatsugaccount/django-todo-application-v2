# Django Todo Application

## Project Overview

The Django Todo Application is a web-based task management system developed using Python, Django, HTML, CSS, and PostgreSQL.

It allows users to create, view, update, and delete tasks through a simple web interface.

## Technologies Used

- **Python:** Application programming language
- **Django:** Server-side web framework
- **PostgreSQL:** Relational database management system
- **Psycopg:** PostgreSQL database adapter
- **HTML:** Web page structure
- **CSS:** Web page styling

## Features

- Create new tasks
- View all tasks
- View individual task details
- Update existing tasks
- Delete tasks with confirmation
- Track task completion status
- Validate task titles to prevent empty or whitespace-only entries

## Project Structure

```text
django-todo-application/
├── manage.py
├── requirements.txt
├── .gitignore
├── README.md
├── todo_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── tasks/
    ├── migrations/
    ├── templates/
    │   └── tasks/
    │       ├── base.html
    │       ├── task_list.html
    │       ├── task_detail.html
    │       ├── task_form.html
    │       └── task_confirm_delete.html
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    └── views.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/saswatsugaccount/django-todo-application-v2.git
cd django-todo-application-v2
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Set the Django secret key and PostgreSQL database password as environment variables.

Windows PowerShell:

```powershell
$env:DJANGO_SECRET_KEY = python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

$env:TODO_DB_PASSWORD = Read-Host "Enter your PostgreSQL database password"

### 5. Configure PostgreSQL

Create a PostgreSQL database named `todo_db` and configure the database user and permissions to match the Django database settings.

### 6. Apply database migrations

```powershell
python manage.py migrate
```

### 7. Start the development server

```powershell
python manage.py runserver
```

Open the application at:

http://127.0.0.1:8000/

## Database Model

The application uses a `Todo` model containing:

- `title`: Task title
- `description`: Task description
- `completed`: Completion status
- `created_at`: Date and time the task was created

## Testing and Verification

The following application operations have been manually verified:

- PostgreSQL database connection
- Task creation
- Task listing and detail viewing
- Task updating
- Task deletion
- Empty-title validation
- Cancellation of deletion
- PostgreSQL record verification
- Unique primary key verification
- HTTP 404 response when accessing a deleted task
- Django system check

## Author

Developed as part of a Django Todo Application lab worksheet.
