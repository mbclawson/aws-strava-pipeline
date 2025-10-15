# Strava Activity Data Pipeline

> A serverless ETL pipeline that extracts Strava activity data and stores it in S3 for analysis

## Overview
[Brief description of what this project does and the business problem it solves]

## Technical Architecture
[Description of the overall system design and data flow]

### Tech Stack
- **Cloud Platform:** AWS
- **Infrastructure as Code:** Terraform
- **Compute:** AWS Lambda
- **Storage:** AWS S3
- **Security:** AWS Secrets Manager
- **Language:** Python 3.x
- **Libraries:** boto3, requests, pandas

## Key Features
- **Automated Token Refresh:** [Description]
- **Paginated API Handling:** [Description]
- **Secure Credential Management:** [Description]
- **Serverless Architecture:** [Description]

## Infrastructure Components

### AWS Lambda Function
[Description of the Lambda function and its role]

### S3 Bucket
[Description of how data is stored and organized]

### Secrets Manager
[Description of credential management approach]

## Data Pipeline Flow

1. **Token Refresh**
   - [Steps involved]

2. **Data Extraction**
   - [API interaction details]

3. **Data Transformation**
   - [Processing steps]

4. **Data Loading**
   - [Storage approach]

## Technical Highlights

### OAuth Token Management
[Explanation of how you handle token refresh and secure storage]

### Error Handling & Resilience
[How the pipeline handles failures and edge cases]

### Pagination Strategy
[Approach to handling large datasets from the Strava API]

## Setup & Deployment

### Prerequisites
- AWS Account with appropriate permissions
- Terraform installed
- Strava API credentials (Client ID, Client Secret, Refresh Token)
- Python 3.x

### Deployment Steps
1. [Step-by-step instructions]

### Environment Configuration
[Required variables and configuration]

## Project Structure
```
simple-strava-pipeline/
├── src/
│   └── lambda_function.py    # Core ETL logic
├── terraform/
│   ├── main.tf              # Provider configuration
│   ├── lambda.tf            # Lambda function setup
│   ├── s3.tf                # S3 bucket configuration
│   ├── secretsmanager.tf   # Secrets management
│   └── variables.tf         # Terraform variables
└── README.md
```

## Skills Demonstrated
- **Cloud Architecture:** Serverless design patterns on AWS
- **Infrastructure as Code:** Terraform for reproducible deployments
- **API Integration:** RESTful API consumption with OAuth2
- **Data Engineering:** ETL pipeline development
- **Security:** Secret management and IAM best practices
- **Python Development:** Clean, maintainable code with proper error handling

## Future Enhancements
- [ ] [Potential improvement 1]
- [ ] [Potential improvement 2]
- [ ] [Potential improvement 3]

## Lessons Learned
[Brief reflection on technical challenges and solutions]

## Contact
[Your contact information or link to portfolio]
