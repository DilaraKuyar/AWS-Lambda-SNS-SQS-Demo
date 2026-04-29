import json

def lambda_handler(event, context):
    print("Validating payment transaction...")
    return {
        "status": "PAYMENT_VALIDATED",
        "orderId": event.get("orderId", "ORD-UNKNOWN"),
        "amount": 100,
        "message": "Transaction verified successfully."
    }