# ExecNet – Remote Command Execution & Management Platform

ExecNet is a Python Flask-based web application designed to provide a centralized interface for managing users and controlling access to system-level services, including command execution, script execution, and file uploads.

The platform provides separate Admin and Employee dashboards, user invitation and authentication functionality, service access controls, and an interactive command interface using Flask-SocketIO.

## 🚀 Features

### 1. User Authentication
- User login and logout.
- Password hashing for account security.
- Invitation-based user registration.
- Account verification through invitation tokens.
- Role-based dashboard redirection.

### 2. Admin Dashboard
- Dedicated administrator dashboard.
- Invite new employees.
- Manage access to application services.
- Enable or disable individual services.
- View application logs.

### 3. Employee Dashboard
- Dedicated employee dashboard.
- Access enabled services.
- Interactive command shell.
- Script execution interface.
- File upload functionality.

### 4. Command Execution
- Interactive command interface.
- Real-time communication using Flask-SocketIO.
- Command output and error display.
- Command execution timeout handling.

### 5. Script Execution
- Upload and execute supported script formats:
  - Python (`.py`)
  - Batch (`.bat`)
  - PowerShell (`.ps1`)

### 6. File Management
- Upload files through the web interface.
- Store uploaded files in the application directory.

### 7. Command Suggestions
- Natural-language-based command suggestions.
- Keyword matching.
- Synonym-based command identification using NLTK WordNet.

### 8. Email Integration
- Email-based employee invitations.
- SMTP integration using Zoho Mail.
- Asynchronous email sending.

---

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Real-time Communication | Flask-SocketIO |
| Database | MySQL |
| ORM | Flask-SQLAlchemy |
| Database Migrations | Flask-Migrate, Alembic |
| Authentication | Flask-Login |
| Password Security | Werkzeug |
| NLP | NLTK, WordNet |
| Email Service | Zoho SMTP |

---

## 📁 Project Structure

```text
ExecNet/
│
├── app/
│   ├── routes/
│   │   ├── admin.py
│   │   ├── authRoutes.py
│   │   └── client.py
│   │
│   ├── static/
│   │   ├── css/
│   │   └── javascript/
│   │
│   ├── templates/
│   │   ├── admin/
│   │   ├── authentication/
│   │   └── employee/
│   │
│   ├── utils/
│   │   ├── database/
│   │   ├── function/
│   │   └── sendMail.py
│   │
│   └── __init__.py
│
├── migrations/
│   └── versions/
│
├── certs/
│
├── uploads/
│
├── .gitignore
├── launch.py
└── requirements.txt
```

---

## ⚙️ Installation and Setup

### Prerequisites

Install the following before running ExecNet:

- Python 3.12 or compatible version.
- MySQL Server.
- Git.
- A code editor such as Visual Studio Code.

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ExecNet.git
```

Navigate into the project:

```bash
cd ExecNet
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

For Linux/macOS:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure MySQL Database

1. Start your MySQL server.
2. Create a database named `execnet`.
3. Configure the database connection in `app/__init__.py`.

**Important:** The current project has a hardcoded database connection string. Before running it on another computer, replace it with an environment-based configuration.

For example:

```python
import os

app.secret_key = os.environ["FLASK_SECRET_KEY"]

app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]
```

Set the corresponding environment variables locally. Never commit real passwords or secret keys.

### Step 5: Configure Email (Optional)

Create a local `.env` file for email configuration:

```env
ZOHOMAIL_USER=your_email@example.com
ExecNet_PASSWORD=your_email_app_password
```

Do not upload this file to GitHub.

### Step 6: Configure SSL Certificates

The current `launch.py` expects SSL certificate files at:

```text
certs/
├── cert.pem
└── key.pem
```

Provide valid certificates locally and never publish private keys.

### Step 7: Initialize the Database

Apply the existing database migrations:

```bash
flask --app "app:createApp" db upgrade
```

### Step 8: Run the Application

```bash
python launch.py
```

The current application is configured to listen on:

```text
https://127.0.0.1:5000
```

Open the address in your browser after configuring the local SSL certificates.

---

## 🔐 Security Considerations

ExecNet includes functionality that can execute system commands and uploaded scripts.

For this reason:

- Use only in authorized and controlled environments.
- Never expose the application directly to the public internet in its current configuration.
- Use strong authentication and proper administrator authorization checks.
- Validate and restrict uploaded files.
- Store passwords and secret keys in environment variables.
- Protect database credentials.
- Use secure HTTPS configuration.
- Apply operating-system-level permissions and execution restrictions.
- Review and monitor application logs.

**Warning:** Command and script execution can affect the host machine. Appropriate security controls and isolation are essential before deployment.

---

## 🎯 Project Objective

The main objective of ExecNet is to develop a centralized web-based platform for user management and controlled access to system-level operations through an interactive interface.

It combines web technologies, database management, real-time communication, authentication, and command execution into a single application.

---

## 👨‍💻 Author

**Project:** ExecNet  
**Category:** Python Web Application  
**Backend:** Flask  
**Database:** MySQL  
