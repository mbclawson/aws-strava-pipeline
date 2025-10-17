# AWS Strava Data Pipeline
> A serverless ETL pipeline that extracts Strava activity data and stores it in S3 for analysis.

## Overview
What problem are we solving?

From a training analysis perspective, Strava's free tier leaves much to be desired.  With a little bit of setup and elbow grease, I've created this data pipeline to facilitate getting my hands on _all_ my Strava activities in an easy to use CSV!

Naturally this project was also great practice with Terraform and how to operate within AWS cheaply and effectively.

### Tech Stack
- AWS
   - Lambda
   - S3
   - Secrets Manager
- Terraform
- Python (boto3, requests, pandas)

## How It Works
The Lambda function orchestrates the entire data pipeline:

1. **Token Refresh:** Retrieves Strava tokens from AWS Secrets Manager and refreshes them via Strava's API
2. **Data Extraction:** Executes paginated GET requests to fetch all activity data from Strava's API
3. **File Creation:** Creates a CSV in memory
4. **Data Loading:** Uploads the CSV to S3 for downstream analysis (Google Sheets, Snowflake external stages, etc.)

**Security:** Strava credentials and tokens are stored as key-value pairs in a single AWS Secrets Manager secret.  This keeps things streamlined and cost-effective!

**Scheduling:** You may notice that there is technically no scheduling mechanism for this pipeline.  This is _intentional_ as I have other non-AWS Strava projects in flight.  Multiple projects create an issue around token refreshes and mismatches.

## Project Structure
```
simple-strava-pipeline/
├── src/           # Contains core ETL logic
├── terraform/     # .tf files to manage Resources
└── README.md
```

## Development Process
This project was built with **Claude Code in Learning Mode**. Instead of auto-generating all code, Learning Mode had me implement key pieces hands-on while providing guidance on AWS patterns, Terraform setup, and API best practices. Great way to learn by doing while having an experienced pair programmer in your corner.

## Skills Demonstrated
- **Cloud Architecture:** Serverless design patterns on AWS
- **Infrastructure as Code:** Terraform for reproducible deployments
- **APIs:** RESTful API patterns
- **Data Engineering:** ETL pipeline development
- **Security:** Secret management and IAM
- **Python Development:** Clean, maintainable code with error handling

## Future Enhancements
- Incremental GET requests for activities
- Updating existing CSV in S3 vs creating a new one each run

## Contact
- [Website](https://mbclawson.github.io/)
- [LinkedIn](https://www.linkedin.com/in/matthew-clawson-1b8b6b30/)
