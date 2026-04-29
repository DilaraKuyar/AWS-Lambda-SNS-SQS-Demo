import boto3
import json

def lambda_handler(event, context):
    sns = boto3.client('sns')
    
    topic_arn = "arn:aws:sns:eu-north-1:942909610975:OrderNotificationTopic"
    
    message_to_send = json.dumps(event)
    
    sns.publish(
        TopicArn=topic_arn,
        Message=message_to_send
    )
    
    return {
        'statusCode': 200,
        'body': json.dumps('Message sent successfuly to SQS')
    }