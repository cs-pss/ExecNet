from app import db
from flask_login import login_user, logout_user
from flask import Blueprint, request, session, redirect, render_template, url_for

from app.utils.database.userTable import User

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):   
            login_user(user)

            if user.role == "employee":
                return redirect("client/dashboard")   
            elif user.role == "admin":
                return redirect("admin/dashboard")
        else:
            return "Invalid credentials", 401                      
    return render_template("authentication/login.html")         

@auth_bp.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("auth_bp.login"))  
    
@auth_bp.route("/accept-invite", methods=["GET", "POST"])
def accept_invite():
    token = request.values.get("token")
    user = User.query.filter_by(invite_token=token).first()

    if not user or user.is_verified or not user.is_invite_valid():
        return "Invalid or expired token", 400

    if request.method == "POST":
        raw_password = request.form.get("password")
        user.set_password(raw_password)
        user.is_verified = True
        user.invite_token = None
        db.session.commit()
        return "Account activated" 
        
    return render_template("authentication/acceptInvite.html", user=user, token=token)
