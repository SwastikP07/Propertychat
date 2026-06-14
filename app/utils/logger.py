import datetime

def log_event(message):

    with open("logs.txt", "a") as f:
        f.write(f"{datetime.datetime.now()} - {message}\n")