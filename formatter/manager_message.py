# formatter/manager_message.py
# Builds the message that gets sent to the manager

from datetime import datetime


def format_manager_message(emp_id, request, status, reason, impact):
    # build a formatted summary message
    message = f"""EMPLOYEE REQUEST SUMMARY
-----------------------
Employee ID     : {emp_id}
Request Type    : {request['request_type'].upper()}
Description     : {request['description']}
Submitted At    : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

System Status   : {status}
Decision Reason : {reason}
Impact Level    : {impact}

Action Required:
Please review and take necessary action."""

    return message
