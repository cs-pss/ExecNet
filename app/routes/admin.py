import os
import logging
from datetime import datetime
from flask_login import login_required, current_user
from werkzeug.security import generate_password_hash
from flask import Blueprint, session, request, render_template, redirect, current_app, flash, url_for

from app import db
from app.utils.database.userTable import User
from app.utils.sendMail import send_email, send_email_async
from app.utils.database.serviceTable import ServiceAccess

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template("admin/adminDashboard.html", user=current_user)

@admin_bp.route("/invite", methods=["POST"])
@login_required
def invite_user():
    name = request.form.get("name")
    email = request.form.get("email")
    role = request.form.get("role")
    raw_password = request.form["password"]
    hashed_password = generate_password_hash(raw_password)

    if not name or not email or not role:
        return "Missing required fields", 400

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return "User already exists", 409

    user = User(
        name=name,
        email=email,
        role=role,
        password_hash=hashed_password,
        is_verified=False,
        invited_by=current_user.id,  
        created_by=datetime.utcnow()
    )

    user.generate_invite_token()

    try:
        db.session.add(user)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return f"Database error: {str(e)}", 500
    
    subject = "You're invited to join ExecNet"
    body = f"""
    👋 Hello {user.name},

    💻 You've been invited by {current_user.name} to join **ExecNet** — our secure internal tool for server access and collaboration.  

    🔑 Click the link below to set your password and activate your account:  
    ➡️ https://127.0.0.1:5000/accept-invite?token={user.invite_token}

    ⏳ Note: This link will expire in 48 hours.  

    Thanks & Regards,  
    The ExecNet Team 🚀
    """
    send_email_async(to=user.email, subject=subject, body=body)
    logging.info(f"Admin : {current_user.name} invited : {name} Code Line : ")
    return f"<p style='color:green;'>User {name} invited successfully!</p>"

@admin_bp.route("/service-access", methods=["GET", "POST"])
@login_required
def update_service_access():
    access = ServiceAccess.query.first()
    if not access:
        access = ServiceAccess()
        db.session.add(access)
        db.session.commit()    

    if request.method == "POST":
        access.toggle_service("command_prompt", "command_prompt" in request.form, current_user.id)
        access.toggle_service("script_execution", "script_execution" in request.form, current_user.id)
        access.toggle_service("file_upload", "file_upload" in request.form, current_user.id)
        db.session.commit()

        toggles = {
            'command_prompt': bool(request.form.get('command_prompt')),
            'script_execution': bool(request.form.get('script_execution')),
            'file_upload': bool(request.form.get('file_upload'))
        }

        for service, value in toggles.items():
            logging.info(f"Admin : {current_user.name} set {service} = {value} Code Line : ")

        return "<p style='color:green;'>Service access updated successfully.</p>"
    return render_template("serviceAccess.html", access=access)

@admin_bp.route('/load/<section>')
@login_required
def load_section(section):
    if section == 'invite_user':
        return render_template('admin/inviteForm.html')
    elif section == 'service_access':
        access = ServiceAccess.query.first()
        if not access:
            access = ServiceAccess()
            db.session.add(access)
            db.session.commit() 
        return render_template('admin/serviceAccess.html', access=access)
    elif section == 'view_logs':
        return view_logs()
    else:
        return "<p>Invalid section.</p>"

def view_logs():
    project_root = os.path.dirname(current_app.root_path)
    log_path = os.path.join(project_root, 'logs', 'app.log')
    try:
        with open(log_path, 'r') as f:
            lines = f.readlines()[-100:]
        return render_template("admin/logs.html", logs=reversed(lines))
    except Exception as e:
        print("Log Error : ", log_path)
        print("Exception : ", e)
        flash(f"Error reading logs: {e}", "danger")
        return redirect(url_for('admin.dashboard'))
