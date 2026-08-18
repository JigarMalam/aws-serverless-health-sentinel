import urllib.request
import boto3
import os
import json
import time

cloudwatch = boto3.client('cloudwatch', region_name=os.getenv('AWS_REGION', 'ap-south-1'))
# Accepts comma-separated URLs: "https://google.com,https://github.com"
TARGET_URLS = os.getenv('TARGET_URLS', 'https://httpbin.org/status/200,https://www.google.com').split(',')

def lambda_handler(event, context):
    results = []
    
    for url in TARGET_URLS:
        target = url.strip()
        start_time = time.time()
        status = 0
        
        try:
            req = urllib.request.Request(target, headers={'User-Agent': 'AWS-HealthSentinel/1.0'})
            with urllib.request.urlopen(req, timeout=5) as response:
                status = response.getcode()
                latency = (time.time() - start_time) * 1000
        except Exception:
            status = 500
            latency = (time.time() - start_time) * 1000

        # Push metrics to CloudWatch tagged with the specific URL dimension
        cloudwatch.put_metric_data(
            Namespace='DevOps/HealthSentinel',
            MetricData=[
                {
                    'MetricName': 'EndpointLatency',
                    'Dimensions': [{'Name': 'TargetUrl', 'Value': target}],
                    'Value': latency,
                    'Unit': 'Milliseconds'
                },
                {
                    'MetricName': 'EndpointAvailability',
                    'Dimensions': [{'Name': 'TargetUrl', 'Value': target}],
                    'Value': 1 if status == 200 else 0,
                    'Unit': 'Count'
                }
            ]
        )

        results.append({
            'target': target,
            'http_status': status,
            'latency_ms': round(latency, 2),
            'status': 'UP' if status == 200 else 'DOWN'
        })

    return {
        'statusCode': 200,
        'summary': {
            'total_targets': len(results),
            'healthy': sum(1 for r in results if r['status'] == 'UP'),
            'unhealthy': sum(1 for r in results if r['status'] == 'DOWN')
        },
        'results': results
    }