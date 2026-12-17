from app import db
from datetime import datetime

class ServiceAccess(db.Model):
    __tablename__ = "service_access"
    id = db.Column(db.Integer, primary_key=True)
    command_prompt = db.Column(db.Boolean, default=False)
    script_execution = db.Column(db.Boolean, default=False)
    file_upload = db.Column(db.Boolean, default=False)
    updated_by = db.Column(db.Integer)      
    updated_at = db.Column(db.DateTime)

    def toggle_service(self, service_name: str, status: bool, admin_id: int):
        if service_name == "command_prompt":
            self.command_prompt = status
        elif service_name == "script_execution":
            self.script_execution = status
        elif service_name == "file_upload":
            self.file_upload = status
        self.updated_by = admin_id
        self.updated_at = datetime.utcnow()
