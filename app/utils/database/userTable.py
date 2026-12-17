from app import db
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from datetime import datetime, timedelta

class User(db.Model, UserMixin):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)                    
    name = db.Column(db.String(50), nullable=False)                 
    email = db.Column(db.String(120), unique=True, nullable=False)  
    password_hash = db.Column(db.String(256), nullable=False)       
    role = db.Column(db.String(20), default="developer")            
    is_verified = db.Column(db.Boolean, default=False)              
    invite_token = db.Column(db.String(256))                        
    token_expiry = db.Column(db.DateTime)                           
    invited_by = db.Column(db.Integer, db.ForeignKey('users.id'))   
    created_by = db.Column(db.DateTime, default=datetime.utcnow)    
    
    def set_password(self, password):                               
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):                             
        return check_password_hash(self.password_hash, password)

    def generate_invite_token(self, hours_valid=48):                
        import secrets
        self.invite_token = secrets.token_urlsafe(32)
        self.token_expiry = datetime.utcnow() + timedelta(hours=hours_valid)

    def is_invite_valid(self):                                      
        return self.invite_token and datetime.utcnow() <= self.token_expiry

    def verify_user(self):                                          
        self.is_verified = True
        self.invite_token = None
        self.token_expiry = None
        return self
