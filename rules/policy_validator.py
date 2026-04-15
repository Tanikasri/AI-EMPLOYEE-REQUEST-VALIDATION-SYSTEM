# rules/policy_validator.py
# Validates the request against company policy rules

import json
import os
from datetime import datetime


def load_policy():
    # load policy from JSON file
    policy_path = os.path.join(os.path.dirname(__file__), "..", "Policy", "company_policy.json")
    try:
        with open(policy_path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        # fallback default policy if file is missing
        return {
            "wfh": {
                "medical_keywords": ["medical", "sick", "hospital", "doctor"],
                "blocked_reasons": ["personal", "family function", "outing"],
                "allowed_reasons": ["client call", "meeting", "project", "deadline", "internet issue"]
            },
            "leave": {
                "blocked_reasons": ["party", "outing", "personal trip", "vacation"]
            },
            "travel": {
                "official_keywords": ["client", "conference", "meeting", "official", "business", "project"]
            }
        }


def validate_request(request):
    POLICY = load_policy()

    req_type = request["request_type"]
    desc = request["description"].lower()
    req_date = request["request_date"]
    medical = request["medical_flag"]

    # reject if date is in the past
    if req_date < datetime.now().date():
        return "REJECTED", "Request date is in the past"

    # WFH rules
    if req_type == "wfh":
        for word in POLICY["wfh"]["medical_keywords"]:
            if word in desc:
                return "EXCEPTION", "Medical WFH requires manager approval"
        for word in POLICY["wfh"]["blocked_reasons"]:
            if word in desc:
                return "REJECTED", "WFH not allowed for personal reasons"
        for word in POLICY["wfh"]["allowed_reasons"]:
            if word in desc:
                return "APPROVED", "WFH approved as per policy"
        return "REJECTED", "Invalid WFH reason"

    # Leave rules
    if req_type == "leave":
        if medical:
            return "APPROVED", "Medical leave approved"
        for word in POLICY["leave"]["blocked_reasons"]:
            if word in desc:
                return "REJECTED", "Personal leave not allowed"
        return "EXCEPTION", "Leave requires manager approval"

    # Travel rules
    if req_type == "travel":
        for word in POLICY["travel"]["official_keywords"]:
            if word in desc:
                return "EXCEPTION", "Official travel requires manager approval"
        return "REJECTED", "Personal travel not allowed"

    # Asset request always goes to manager
    if req_type == "asset":
        return "EXCEPTION", "Asset request requires manager approval"

    return "REJECTED", "Invalid request type"
