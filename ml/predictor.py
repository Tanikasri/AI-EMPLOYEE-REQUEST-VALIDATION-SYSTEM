# ml/predictor.py
# Predicts the impact level of a request on the team

def predict_impact(request_type):
    request_type = request_type.lower()

    # leave has the highest impact on team
    if request_type == "leave":
        return "HIGH"

    # travel, wfh, asset have medium impact
    elif request_type in ["travel", "wfh", "asset"]:
        return "MEDIUM"

    # everything else is low impact
    else:
        return "LOW"
