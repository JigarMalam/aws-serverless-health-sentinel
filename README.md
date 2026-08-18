# AWS Serverless Health Sentinel & Automated CI/CD

An automated, serverless uptime and latency monitoring tool built with Python (Boto3) and AWS Lambda, integrated with GitHub Actions for automated linting and deployment packaging.

##  Architecture

```mermaid
graph LR
    A[Git Push / PR] --> B[GitHub Actions CI]
    B --> C[Flake8 Linting & Zip Packaging]
    C --> D[AWS Lambda: Sentinel Handler]
    E[EventBridge Cron] --> D
    D --> F[Target Application / ALB]
    D --> G[CloudWatch Custom Metrics]
```

##  Key Features
- **Zero-Server Overhead:** Pure serverless uptime checker running on AWS Lambda & EventBridge.
- **Observability:** Publishes real-time HTTP response times and availability status to Amazon CloudWatch.
- **Automated CI/CD:** GitHub Actions triggers on every push to `main`, validating syntax and packaging deployable artifacts.
- **Python / Boto3 SDK:** Native AWS SDK integration for metric ingestion.

##  Tech Stack
- **Cloud Provider:** AWS (Lambda, CloudWatch, EventBridge, IAM)
- **CI/CD:** GitHub Actions
- **Language & SDK:** Python 3.11, Boto3
- **IaC Ready:** Compatible with Terraform and AWS SAM

  ## Screenshots & Verification

### 1. CLI Execution & Status Output
![CLI Output](./screenshots/cli.png)

### 2. AWS Lambda Execution Result
![Lambda Console]('./screenshots/CloudWatchMetrics.png')

### 3. CloudWatch Custom Metrics
![CloudWatch Metrics](./screenshots/HealthSentinel.png)
