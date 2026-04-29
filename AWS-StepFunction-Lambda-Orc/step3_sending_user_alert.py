import json

def lambda_handler(event, context):
    print("Sending notification to customer...")
    return {
        "status": "NOTIFICATION_SENT",
        "deliveryMethod": "Email/SMS",
        "message": "Customer has been notified about the shipment."
    }