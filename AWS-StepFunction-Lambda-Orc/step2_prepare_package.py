import json

def lambda_handler(event, context):
    print("Preparing package for shipment...")
    return {
        "status": "PACKAGE_READY",
        "trackingId": "TRK-987654321",
        "warehouse": "Stockholm-Main",
        "message": "Items picked and packed."
    }