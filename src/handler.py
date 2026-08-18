import urllib.request
import boto3
import os
import json
import time

cloudwatch = boto3.client('cloudwatch', region_name=os.getenv('AWS_REGION', 'ap-south-1'))
TARGET_URL = os.getenv('TARGET_URL', 'https://httpbin.org/status/200')

def lambda_handler(event, context):
    start_time = time.time()
    status = 0
    latency = 0
    
    try:
        req = urllib.request.Request(TARGET_URL, headers={'User-Agent': 'AWS-HealthSentinel/1.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            status = response.getcode()
            latency = (time.time() - start_time) * 1000
    except Exception as e:
        status = 500
        latency = (time.time() - start_time) * 1000

    # Publish Custom Metric to CloudWatch
    cloudwatch.put_metric_data(
        Namespace='DevOps/HealthSentinel',
        MetricData=[
            {'MetricName': 'EndpointLatency', 'Value': latency, 'Unit': 'Milliseconds'},
            {'MetricName': 'EndpointAvailability', 'Value': 1 if status == 200 else 0, 'Unit': 'Count'}
        ]
    )

    return {
        'statusCode': 200,
        'body': json.dumps({'target': TARGET_URL, 'http_status': status, 'latency_ms': latency})
    }