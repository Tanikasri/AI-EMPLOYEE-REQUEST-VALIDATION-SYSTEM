# utils/logger.py
# Logs each request to a text file

import os
from datetime import datetime


def log_request(emp_id, request, status, reason):
    # create logs folder if it doesn't exist
    os.makedirs("logs", exist_ok=True)

    log_file = "logs/requests.log"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # write log entry
    with open(log_file, "a") as f:
        f.write(f"[{timestamp}] EMP:{emp_id} | TYPE:{request['request_type']} | STATUS:{status} | REASON:{reason}\n")
