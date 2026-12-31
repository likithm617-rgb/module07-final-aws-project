import json
from datetime import datetime, timezone

def lambda_handler(event, context):
    payload = {
        "message": "Hello from AWS Lambda (likith-hello-api)!",
        "project": "Module 07 — Final AWS Cloud Deployment",
        "region": "ap-south-1",
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET,OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type"
        },
        "body": json.dumps(payload)
    }
