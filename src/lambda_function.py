# read tokens from secrets manager
# refresh tokens with api call -> write back to secrets manager
# with updated tokens, hit paginated api, create csv in memory
# write to s3 bucket

import boto3
from botocore.exceptions import ClientError
import requests
import time
import pandas as pd
import json
from io import StringIO

def get_strava_secrets():
    secret_name = "simple-strava-api-secrets"
    region_name = "us-west-2"

    # Create a Secrets Manager client
    session = boto3.session.Session()
    client = session.client(
        service_name='secretsmanager',
        region_name=region_name
    )

    try:
        get_secret_value_response = client.get_secret_value(
            SecretId='simple-strava-api-secrets'
        )
    except ClientError as e:
        raise e

    if 'SecretString' in get_secret_value_response:
        secret = get_secret_value_response['SecretString']
        secret_json = json.loads(secret)

    client_id = secret_json['client_id']
    client_secret = secret_json['client_secret']
    refresh_token = secret_json['refresh_token']

    return client_id, client_secret, refresh_token, client, secret_json

def refresh_access_token():

    client_id, client_secret, refresh_token, client, secret_json = get_strava_secrets()

    url = 'https://www.strava.com/api/v3/oauth/token'

    data = {
        'client_id': client_id,
        'client_secret': client_secret,
        'grant_type': 'refresh_token',
        'refresh_token': refresh_token
    }

    response = requests.post(url, data=data)
    if response.status_code != 200:
        raise Exception(f'Strava token refresh failed with status code: {response.status_code}')
    response_json = response.json()

    secret_json['refresh_token'] = response_json['refresh_token']
    secret_json['access_token'] = response_json['access_token']

    client.update_secret(
        SecretId='simple-strava-api-secrets',
        SecretString=json.dumps(secret_json)
    )

    new_access_token = response_json['access_token']

    return new_access_token

def get_all_strava_activities() -> list:
    url = 'https://www.strava.com/api/v3/athlete/activities'
    access_token = refresh_access_token()
    header = {'Authorization': 'Bearer ' + access_token}
    current_epoch = int(time.time())
    all_activity_data = []
    page = 1

    while True:
        params = {
            'before': current_epoch,
            'after': 0,
            'page': page,
            'per_page': '200'
        }

        response = requests.get(url, headers = header, params = params)

        if response.status_code == 200:
            current_page_data = response.json()
            all_activity_data.extend(current_page_data)
            print(f'appended page {page} to all data dict')

            # check if response is empty or the page number is greater than 20.  if so, break the loop
            if not current_page_data or page > 20:
                print('empty response received or page number greater than 20. exiting loop.\n')
                break
            else:
                page += 1

    return all_activity_data

def upload_csv_to_s3(event, context):
    all_activity_data = get_all_strava_activities()
    df = pd.json_normalize(all_activity_data)

    # Create CSV in memory
    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)
    csv_data = csv_buffer.getvalue()

    # Upload to S3
    bucket_name = "simple-strava-activities"
    region_name = "us-west-2"

    session = boto3.session.Session()
    s3_client = session.client(
        service_name='s3',
        region_name=region_name
    )

    s3_client.put_object(
        Body=csv_data,
        Bucket=bucket_name,
        Key='activities.csv'
    )

    print('activities.csv uploaded to S3!\n')

if __name__ == "__main__":
    upload_csv_to_s3()
