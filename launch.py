import os
import logging
from app import createApp, socketio
from app.utils.function.Executer import runCommand

app = createApp()

@socketio.on("command")
def handleCommand(command):
    if(command.strip().lower() == "exit"):
        socketio.emit("exit")
        return
    output = runCommand(command)
    socketio.emit("response", output)

log_dir = os.path.join(os.path.dirname(__file__), 'logs')
os.makedirs(log_dir, exist_ok=True)
logging.basicConfig(filename=os.path.join(log_dir, 'app.log'), level=logging.INFO, format='%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]')

if(__name__ == "__main__"):
    logging.info("Flask app initialized and ready to run.")
    socketio.run(app, host="127.0.0.1", port=5000, debug=True, ssl_context=("certs/cert.pem", "certs/key.pem"))

