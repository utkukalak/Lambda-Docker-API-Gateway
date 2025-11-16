import json, base64, os
import joblib
import numpy as np

MODEL_PATH = os.environ.get("MODEL_PATH", "/var/task/models/model.pickle")

# exact order used in training
EXPECTED_FEATURES = ["store_id","year","month","day","weekday"]

model = joblib.load(MODEL_PATH)

def _parse_payload(event):
    body = event.get("body", None)
    if body is None:
        return event if isinstance(event, dict) else {}
    if event.get("isBase64Encoded"):
        body = base64.b64decode(body or b"").decode("utf-8")
    if isinstance(body, (bytes, bytearray)):
        body = body.decode("utf-8")
    if isinstance(body, str):
        try:
            return json.loads(body)
        except Exception:
            return {"features": body}
    return body or {}

def _features_to_array(feats):
    # allow list OR dict
    if isinstance(feats, dict):
        x = [feats.get(k, None) for k in EXPECTED_FEATURES]
    else:
        x = feats
    return np.asarray([x], dtype=float)

def lambda_handler(event, context):
    payload = _parse_payload(event)
    feats = payload.get("features")
    if feats is None:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "error": "Provide 'features' as list or dict.",
                "expected_order": EXPECTED_FEATURES
            })
        }
    try:
        X = _features_to_array(feats)
        y = float(model.predict(X)[0])  # regression output
        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"prediction": y, "features_order": EXPECTED_FEATURES})
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": str(e)})
        }