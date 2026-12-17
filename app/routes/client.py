import os, tempfile, subprocess, logging
from werkzeug.utils import secure_filename
from flask_login import login_required, current_user
from flask import Blueprint, render_template, request, jsonify

from app.utils.database.serviceTable import ServiceAccess
from app.utils.function.Executer import saveFile, runScript
from app.utils.function.CommandSuggestion import suggestCommand

client_bp = Blueprint("client", __name__)

@client_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template("employee/employeeDashboard.html", user=current_user)

@client_bp.route("/load/<feature>")
@login_required
def load_feature(feature):
    access = ServiceAccess.query.first()
    if not access:
        return "<p>Access Denied: Service access configuration missing.</p>", 500

    if feature == "command_shell":
        if access.command_prompt:
            logging.info(f"Employee : {current_user.name} accessed Command Shell service")
            return render_template("employee/terminal.html")
        else:
            return "<p>Access Denied</p>", 403
    elif feature == "script_execution":
        if access.script_execution:
            return render_template("employee/upload.html")
        else:
            return "<p>Access Denied</p>", 403
    elif feature == "file_upload":
        if access.file_upload:
            return render_template("employee/uploadFile.html")
        else:
            return "<p>Access Denied</p>", 403
    else:
        return "<p>Invalid feature.</p>"

@client_bp.route("/execute-script", methods=["POST"])
@login_required
def execute_script():
    file = request.files.get("script")
    if not file:
        return jsonify({"output": "No File Uploaded"}), 400

    filename = secure_filename(file.filename)
    extension = os.path.splitext(filename)[1].lower()

    if extension not in [".bat", ".py", ".ps1"]:
        return jsonify({"output": "Unsupported File Type"}), 400

    tempPath = os.path.join(tempfile.gettempdir(), filename)
    file.save(tempPath)

    output = runScript(tempPath, extension)
    os.remove(tempPath)
    logging.info(f"Employee : {current_user.name} executed script file: {filename}")
    return jsonify({"output": output})

@client_bp.route("/upload-file", methods=["POST"])
@login_required
def upload_file():
    file = request.files.get("file");
    if(not file):
        return "NO FILE UPLOADED", 400
    try:
        result = saveFile(file)
        if(result):
            logging.info(f"Employee : {current_user.name} uploaded file: {file.filename}")
            return f"File {file.filename} Uploaded Successfully."
    except Exception as e:
        return f"File {filename} Unable To Upload: {str(e)}", 500

@client_bp.route("/suggest-command", methods=["POST"])
@login_required
def suggest_command():
    data = request.get_json()
    query = data.get("query", "").strip()
    if not query:
        return jsonify({"command": None}), 400
    command = suggestCommand(query)
    logging.info(f"Employee : {current_user.name} accessed Command Suggestion service")
    return jsonify({"command": command or None})
