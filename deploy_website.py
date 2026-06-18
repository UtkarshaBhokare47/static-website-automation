import boto3
import json

bucket_name = "utkarsha-static-website-demo"

s3 = boto3.client("s3")

# Create Bucket
s3.create_bucket(Bucket=bucket_name)

print("Bucket Created")

# Enable Website Hosting
website_configuration = {
    'IndexDocument': {'Suffix': 'index.html'}
}

s3.put_bucket_website(
    Bucket=bucket_name,
    WebsiteConfiguration=website_configuration
)

print("Website Hosting Enabled")

# Upload HTML
s3.upload_file(
    'website/index.html',
    bucket_name,
    'index.html',
    ExtraArgs={'ContentType': 'text/html'}
)

print("index.html Uploaded")