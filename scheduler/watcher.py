LOG_FILE = "logs/app.log"

def check_logs():
    with open(LOG_FILE, "r") as f:
        content = f.read()

    if "ERROR" in content:
        print("Error Found")
        return content

    return None