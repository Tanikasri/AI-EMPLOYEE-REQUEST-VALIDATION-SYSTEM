# app.py
# Main Flask app for Employee Request Validator

from flask import Flask, render_template, request, jsonify
from datetime import date

from nlp.extractor import extract_details
from rules.policy_validator import validate_request
from ml.predictor import predict_impact
from formatter.manager_message import format_manager_message
from utils.logger import log_request

app = Flask(__name__)


# home page
@app.route("/")
def home():
    return render_template("request_validator.html")


# validate the request and return the decision
@app.route("/api/validate", methods=["POST"])
def validate():
    data = request.get_json()

    emp_id = data.get("emp_id", "").strip()
    request_type = data.get("request_type", "").strip().lower()
    description = data.get("description", "").strip()

    # check required fields
    if not emp_id or not description:
        return jsonify({"error": "Employee ID and description are required"}), 400

    # extract date and medical flag from description
    extracted = extract_details(description)
    req_date = extracted["request_date"] or date.today()

    # build the request object
    req = {
        "request_type": request_type,
        "description": description,
        "request_date": req_date,
        "medical_flag": extracted["medical_flag"]
    }

    # run policy validation
    status, reason = validate_request(req)

    # predict impact level
    impact = predict_impact(request_type)

    # log the request
    log_request(emp_id, req, status, reason)

    # build manager message
    message = format_manager_message(emp_id, req, status, reason, impact)

    return jsonify({
        "status": status,
        "reason": reason,
        "impact": impact,
        "message": message,
        "request_date": str(req_date),
        "medical_flag": extracted["medical_flag"]
    })


# send notification to manager
@app.route("/api/send_manager", methods=["POST"])
def send_manager():
    data = request.get_json()
    manager_email = data.get("manager_email", "").strip()

    if not manager_email:
        return jsonify({"error": "Manager email is required"}), 400

    # email sending logic can be added here (e.g. smtplib or SendGrid)
    return jsonify({"success": True, "message": f"Request sent to {manager_email}"})


if __name__ == "__main__":
    app.run(debug=True, port=5001)
