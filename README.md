APS 03 — MLOps: Lambda + Docker + API Gateway

📌 Project Overview

This project is part of APS 03 (Insper MLOps).
The goal was to transform the predict route from class 02 into a serverless Lambda function that uses a pre-trained ML model, packaged inside a Docker image, deployed to AWS Lambda via ECR, and exposed through API Gateway.

The model is a pre-trained regression (LightGBM/Scikit-Learn) stored in models/model.pickle.
The Lambda takes structured features and returns a numeric prediction.

📌How to Test the API

Using curl
curl -X POST "https://kir92287i7.execute-api.us-east-2.amazonaws.com/predict" \
  -H "Content-Type: application/json" \
  -d '{"features":{"store_id":3,"year":2025,"month":9,"day":24,"weekday":3}}'

📌Using Python

import requests

endpoint = "https://kir92287i7.execute-api.us-east-2.amazonaws.com"
r = requests.post(f"{endpoint}/predict",
                  json={"features":{"store_id":3,"year":2025,"month":9,"day":24,"weekday":3}})
print(r.status_code, r.text)


🔎 Recovering the API Endpoint

If the API Gateway is deleted and recreated, AWS will generate a new random endpoint.
Run the following PowerShell snippet to find the new URL:

$REGION   = "us-east-2"
$API_NAME = "aps03-api-utkukalak"

$API_ID = aws apigatewayv2 get-apis --region $REGION |
  ConvertFrom-Json | Select-Object -Expand Items |
  Where-Object { $_.Name -eq $API_NAME } | Select-Object -Expand ApiId

$ENDPOINT = aws apigatewayv2 get-api --region $REGION --api-id $API_ID `
  --query ApiEndpoint --output text
$ENDPOINT


Copy the printed URL (e.g., https://xxxxxxx.execute-api.us-east-2.amazonaws.com) and update it in your test commands.