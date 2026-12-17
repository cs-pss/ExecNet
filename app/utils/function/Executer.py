import os
import subprocess
from werkzeug.utils import secure_filename

def runCommand(command):
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=10)
        output = result.stdout.strip()
        error = result.stderr.strip()

        if result.returncode != 0:
            return f"[Error {result.returncode}]\n{error or 'Unknown error occurred.'}"
        return output or "[No output]"
        
    except subprocess.TimeoutExpired:
        return "[Error] Command timed out after 10 seconds."
    except Exception as e:
        return f"[Exception] : {e}"

def runScript(tempPath, extension):
    try:
        if(".bat" == extension):
            terminal = tempPath
        elif(".py" == extension):
            terminal = f"python {tempPath}"
        elif(".ps1" == extension):
            terminal = f"powershell -ExecutionPolicy Bypass -File {tempPath}"
        else:
            return "Unsupported script type", 400
        
        result = subprocess.run(terminal, shell=True, capture_output=True, text=True)
        return result.stdout + result.stderr
    except Exception as e:
        return f"Error : {e}"

def saveFile(file):
    try:
        filename = secure_filename(file.filename)
        savePath = os.path.join("uploads", filename)
        
        os.makedirs("uploads", exist_ok=True)
        file.save(savePath)
        return True
    except Exception as e:
        print("Exception : ", e)
        return False
