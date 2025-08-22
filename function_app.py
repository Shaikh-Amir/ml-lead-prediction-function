import json
import os
import logging
import azure.functions as func
import time

# Simple version for initial deployment
app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

@app.route(route="health", methods=["GET"])
def health_check(req: func.HttpRequest) -> func.HttpResponse:
    """Health check endpoint"""
    logging.info("Health check endpoint called")
    
    return func.HttpResponse(
        json.dumps({
            "status": "healthy",
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "message": "ML Lead Prediction Function is running",
            "endpoints": [
                "/api/health - GET - Health check",
                "/api/predict - POST - Make predictions", 
                "/api/train - POST - Submit training jobs"
            ],
            "azure_ml_config": {
                "subscription_id": os.environ.get('AZURE_ML_SUBSCRIPTION_ID', 'Not configured'),
                "resource_group": os.environ.get('AZURE_ML_RESOURCE_GROUP', 'Not configured'),
                "workspace_name": os.environ.get('AZURE_ML_WORKSPACE_NAME', 'Not configured')
            }
        }),
        status_code=200,
        mimetype="application/json"
    )

@app.route(route="predict", methods=["POST"])
def predict_endpoint(req: func.HttpRequest) -> func.HttpResponse:
    """Prediction endpoint - simplified version for initial deployment"""
    request_start = time.time()
    
    try:
        logging.info("Prediction endpoint called")
        
        req_body = req.get_json()
        
        # Mock prediction for initial deployment
        # Later you can replace this with real ML model loading
        mock_prediction = {
            "action": "predict",
            "prediction": "Won" if hash(str(req_body)) % 2 == 0 else "Lost",
            "probability": f"{65 + (hash(str(req_body)) % 30)}%",
            "message": "Mock prediction - replace with real ML model",
            "total_response_time": f"{time.time() - request_start:.3f}s",
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "input_data": req_body,
            "note": "Function deployed successfully from ARM template"
        }
        
        return func.HttpResponse(
            json.dumps(mock_prediction),
            status_code=200,
            mimetype="application/json"
        )
        
    except Exception as e:
        total_time = time.time() - request_start
        logging.error(f"Prediction error: {e}")
        
        return func.HttpResponse(
            json.dumps({
                "error": str(e),
                "total_time": f"{total_time:.3f}s",
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            }),
            status_code=500,
            mimetype="application/json"
        )

@app.route(route="train", methods=["POST"])
def train_endpoint(req: func.HttpRequest) -> func.HttpResponse:
    """Training endpoint - simplified version for initial deployment"""
    try:
        logging.info("Training endpoint called")
        
        req_body = req.get_json()
        
        # Mock training response for initial deployment
        response = {
            "action": "train",
            "status": "submitted",
            "job_id": f"train_job_{int(time.time())}",
            "message": "Training job submitted successfully (mock)",
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "note": "This is a mock response - integrate with Azure ML for real training",
            "input_params": req_body
        }
        
        return func.HttpResponse(
            json.dumps(response),
            status_code=200,
            mimetype="application/json"
        )
        
    except Exception as e:
        logging.error(f"Training error: {e}")
        
        return func.HttpResponse(
            json.dumps({
                "error": str(e),
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            }),
            status_code=500,
            mimetype="application/json"
        )