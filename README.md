# ☁️ Cloud Cost Calculator (AWS Cost Tracking & Alert System)

A fully serverless AWS project that automatically tracks cloud spending, sends budget alerts, generates weekly cost reports, and displays a dashboard—powered entirely by AWS native services.

This project is designed for **DevOps**, **Cloud Engineers**, and **FinOps beginners** who want hands-on experience with AWS cost monitoring and serverless architectures.

---

## 🚀 Features

### ✅ 1. Automatic AWS Cost Tracking  
Pulls real-time cost data from **AWS Billing Metrics** and **Cost Explorer API**.

### ✅ 2. CloudWatch Billing Alarms  
Triggers when your AWS spend crosses a defined threshold (e.g., ₹500 or $10).

### ✅ 3. SNS Alerts  
Sends notifications via:  
- Email  
- SMS  
- Slack (optional)  
- Teams (optional)

### ✅ 4. Weekly Cost Reports (Lambda)  
A Python Lambda function:  
- Fetches weekly service-wise cost  
- Generates a JSON report  
- Uploads to S3

### ✅ 5. S3 Static Dashboard  
A simple web dashboard that shows the latest cost report.  
(Uses JavaScript to read report from S3.)

### ✅ 6. 100% Serverless  
No EC2.  
No containers.  
Minimal cost.  
Highly scalable.

---

## 🏗️ Architecture
```
AWS Cost Explorer → CloudWatch Billing Metrics
↓
CloudWatch Alarm
↓
SNS
(Email / SMS notifications)
↓
S3 Bucket (Dashboard + Weekly Reports)
↓
Lambda Function
(Weekly Spending Report Generator)
↓
EventBridge (Scheduled trigger)
```
---

## 📦 Tech Stack

| Layer            | Service         |
|------------------|-----------------|
| Compute          | AWS Lambda (Python 3.12) |
| Monitoring       | Amazon CloudWatch |
| Alerts           | Amazon SNS |
| Storage          | Amazon S3 |
| Scheduling       | EventBridge |
| Cost Data        | AWS Cost Explorer API |
| IAM Security     | IAM Roles & Policies |

---

## 🧩 Project Components

### 🔹 1. **CloudWatch Billing Alarm**

Tracks:  
`EstimatedCharges → USD / INR`

Triggers when the threshold is exceeded.

### 🔹 2. **SNS Topic**

Sends alerts to your email or phone.

### 🔹 3. **S3 Bucket**

Stores:  
- `/dashboard/index.html`  
- `/weekly-reports/report-YYYY-MM-DD.json`

***🪣 S3 Bucket Requirements***
Your dashboard bucket must:
- Enable Static Website Hosting
- Set index.html as index document
- Allow public read via this policy:
```
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicRead",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::cloud-cost-tracker-dashboard-pranit/*"
    }
  ]
}
```

### 🔹 4. **Lambda Function**

The Lambda generates weekly cost reports using the code:

---

### 🔹 5. 🌐 Dashboard (index.html)
Dashboard includes:
- Total weekly cost
- Highest spending service
- Number of services used
- Line chart (daily cost trend)
- Pie chart (service-wise distribution)

✔ Fully responsive
✔ Chart.js based
✔ Uses S3 public URLs for JSON cost report

### 🔹 6. ⏱️ Schedule Weekly Reports
EventBridge rule:
```rate(7 days)```

Target:
```weekly-cost-report-generator Lambda```

### 🔹 7. 🔐 IAM Permissions
Lambda Role needs:
```
{
  "Action": [
    "ce:GetCostAndUsage",
    "s3:PutObject",
    "logs:*"
  ],
  "Effect": "Allow",
  "Resource": "*"
}
```


#### 📁 Project Folder Structure
```
cloud-cost-calculator/
│
├── lambda/
│   └── weekly_cost_report.py
│
├── dashboard/
│   └── index.html
│
├── architecture.png
├── README.md
└── iam-policy.json
```

### 🧪 Testing
```
✔ Alarm Test
Lower the alarm threshold (e.g., ₹1)
→ Confirm you receive SNS alert.

✔ Lambda Test
Trigger Lambda manually
→ Check S3 → /weekly-reports for generated file.

✔ Dashboard Test
Open S3 static website URL
→ Confirm report loads.
```

### 📌 Deployment Steps
- Enable Cost Explorer
- Enable CloudWatch Billing Metrics
- Create CloudWatch Alarm
- Create SNS topic + subscription
- Create S3 bucket
- Upload dashboard files
- Create Lambda + IAM role
- Add EventBridge schedule
- Test the system end-to-end