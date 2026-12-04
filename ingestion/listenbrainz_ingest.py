import os
import time
import requests
import boto3
from dotenv import load_dotenv

#Load Tokens
load_dotenv()

S3_BUCKET = os.getenv("S3_BUCKET")
AWS_REGION = os.getenv("AWS_REGION")
SSM_TOKEN_PARAM = os.getenv("SSM_TOKEN_PARAM")
BASE_URL = "https://api.listenbrainz.org/1"

ssm = boto3.client("ssm", region_name=AWS_REGION)
TOKEN = ssm.get_parameter(Name=SSM_TOKEN_PARAM, WithDecryption=True)["Parameter"]["Value"]

# API authorization
AUTH_HEADER = {
    "Authorization": "Token {0}".format(TOKEN),
    "User-Agent": "MusicWarehouse/0.1 (https://github.com/amitp13/music_encyclopedia_data_pipeline)",
}

# API Calls
def call_api(url, params=None):
    while True:
        response = requests.get(url, headers=AUTH_HEADER, params=params)

        # API Rate Limiting
        if response.status_code == 429:
            wait = int(response.headers.get("X-RateLimit-Reset-In", 5))
            print(f"Rate Limited, waiting {wait}s")
            time.sleep(wait)
            continue

        response.raise_for_status

        if int(response.headers.get("X-RateLimit-Remaining", 1)) == 0:
            time.sleep(int(response.headers.get("X-RateLimit-Reset-In", 1)))
        else:
            time.sleep(1)

        return response.json()

# Test Scripts
# 1. Search users
result = call_api(f"{BASE_URL}/search/users", params={"search_term": "vruk1213"})

# 2. Pull listens for vruk1213
result_2 = call_api(f"{BASE_URL}/user/vruk1213/listens", params=None)
print(result_2)