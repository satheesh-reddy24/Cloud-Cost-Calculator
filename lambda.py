import boto3
import datetime
import json

ce = boto3.client('ce')
s3 = boto3.client('s3')

BUCKET_NAME = "cloud-cost-tracker-dashboard-pranit"

def lambda_handler(event, context):

    end = datetime.datetime.utcnow().date()
    start = end - datetime.timedelta(days=7)

    response = ce.get_cost_and_usage(
        TimePeriod={"Start": start.strftime('%Y-%m-%d'), "End": end.strftime('%Y-%m-%d')},
        Granularity='DAILY',
        Metrics=['UnblendedCost'],
        GroupBy=[{"Type": "DIMENSION", "Key": "SERVICE"}]
    )

    report_json = json.dumps(response, indent=4)

    # Save with date
    key = f"weekly-reports/cost-report-{end}.json"
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=key,
        Body=report_json,
        ContentType='application/json'
    )

    # Save as latest
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key="weekly-reports/cost-report-latest.json",
        Body=report_json,
        ContentType='application/json'
    )

    return {"status": "success", "file": key}
