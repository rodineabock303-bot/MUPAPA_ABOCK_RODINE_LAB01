import boto3
from botocore.client import Config

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:9000",
    aws_access_key_id="upl_admin",
    aws_secret_access_key="UplMinio2025",
    config=Config(signature_version="s3v4"),
    region_name="us-east-1",
)

print("Liste des buckets :")
for bucket in s3.list_buckets()["Buckets"]:
    print("-", bucket["Name"])