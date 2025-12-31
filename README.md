# Task Reminder App

A Django-based web application to create, edit, delete, and manage task reminders with a clean Bootstrap UI.  
This project demonstrates full CRUD functionality, reminder notifications, and a professional light-themed interface.

----------

##  Features
- Create, edit, delete, and view tasks
- Set due dates and reminder times
- Automatic notifications via management command (`send_reminders`)
- Professional light-themed UI with Bootstrap
- Consistent design across all pages (list, create, edit, delete, detail)

----------

##  Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/task-reminder.git
   cd task-reminder

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt

3. **Run migrations**
   ```bash
   python manage.py migrate

5. **Start the server**
   ```bash
   python manage.py runserver

----------

## Usage
- Visit http://127.0.0.1:8000/reminders/ to manage tasks.
- Use Windows Task Scheduler (or cron on Linux/Mac) to run:
    python manage.py send_reminders
- at regular intervals for automated notifications.

----------

## Requirements
- Python 3.10+
- Django 5.x
- Bootstrap 5 (via CDN)

----------

## License
This project is open-source. Feel free to use and modify.
