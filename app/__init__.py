from flask import Flask
from flask_login import LoginManager
from flask_socketio import SocketIO
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()                                       
socketio = SocketIO()
login_manager = LoginManager()
migrate = Migrate()

def createApp():
    app = Flask(__name__)
    app.secret_key = "PrathameshSecureKey_2025"

    app.config["SQLALCHEMY_DATABASE_URI"] = "mysql://root:root@localhost/execnet"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    from app.utils.database.userTable import User
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    from app.routes.admin import admin_bp
    from app.routes.client import client_bp
    from app.routes.authRoutes import auth_bp
    
    login_manager.login_view = "auth_bp.login"  # or your actual login route name

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(client_bp, url_prefix="/client")
 
    socketio.init_app(app)
    return app
