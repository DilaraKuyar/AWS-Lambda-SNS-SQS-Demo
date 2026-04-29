# AWS Serverless Order Processing Architecture

This project is a serverless microservices architecture demo simulating e-commerce order processing workflows, built with **AWS Step Functions** and **AWS SNS/SQS** integration. 

The primary goal of this project is to demonstrate how synchronous orchestration and asynchronous event-driven data flows can be efficiently managed in the cloud.

## 🏗️ Architecture Overview

The project highlights two core AWS cloud concepts:
1. **Orchestration (AWS Step Functions):** Sequential execution of interdependent processes ("Validate Payment -> Prepare Package -> Notify Customer") utilizing a State Machine.
2. **Asynchronous Communication & Fanout Pattern (AWS SNS & SQS):** Publishing processed order notifications to an SNS Topic using `boto3`, enabling asynchronous and decoupled distribution to subscribed SQS queues.

## 📂 Directory Structure & Functions

### 1. Step Functions Orchestration (`AWS-StepFunction-Lambda-Orc`)
A series of sequential Lambda functions simulating an order flow. Each function passes its output as the input (event payload) to the subsequent function.

*   **`step1_validate_payment.py`**: Validates the payment for the incoming order. Returns a `PAYMENT_VALIDATED` status along with the transaction amount upon success.
*   **`step2_prepare_package.py`**: Simulates the packaging and warehouse preparation phase for the validated order. Assigns a mock tracking ID (e.g., `TRK-987654321`) and returns a `PACKAGE_READY` status.
*   **`step3_sending_user_alert.py`**: Triggers notification methods (such as Email/SMS) for the packaged order and concludes the workflow with a `NOTIFICATION_SENT` status.

### 2. SNS and SQS Integration (`AWSLambda-SNS-SQS`)
*   **`lambda_function.py`**: Processes incoming event payloads and publishes the message to an Amazon SNS Topic (`arn:aws:sns:eu-north-1:...:OrderNotificationTopic`) using the AWS SDK for Python (`boto3`). This architecture ensures that various decoupled system modules (e.g., billing, inventory management queues) are notified of the same event simultaneously and independently (Fanout pattern).

## 🚀 Technologies Used

*   **Compute:** AWS Lambda (Python 3.x)
*   **Orchestration:** AWS Step Functions
*   **Messaging:** Amazon SNS (Simple Notification Service) & Amazon SQS (Simple Queue Service)
*   **SDK:** Boto3

## ⚙️ Setup and Execution
The functions are designed to be executed directly within the AWS Lambda console environment. Please note that for the SNS publishing function to operate successfully, the corresponding Lambda's IAM execution role must have the `sns:Publish` permission attached.