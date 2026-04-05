import pandas as pd
import boto3
import os
from dotenv import dotenv_values

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
env_path = os.path.join(project_root, ".env")

print("Reading env from:", env_path)
print(".env exists?:", os.path.exists(env_path))

env_vars = dotenv_values(env_path)
print("All env keys found:", env_vars)

def transform_and_upload():
    base_path = os.path.dirname(__file__)
    file_path = os.path.join(base_path, "extracted_news.csv")

    if not os.path.exists(file_path):
        print("ERROR: Run extract script first")
        return

    df = pd.read_csv(file_path)
    df_clean = df.dropna()

    transformed_path = os.path.join(base_path, "cleaned_news.csv")
    df_clean.to_csv(transformed_path, index=False)
    print("SUCCESS: Cleaned file saved")

    bucket_name = env_vars.get("S3_BUCKET_NAME")
    access_key = env_vars.get("AWS_ACCESS_KEY_ID")
    secret_key = env_vars.get("AWS_SECRET_ACCESS_KEY")
    region = env_vars.get("AWS_REGION")

    print("Bucket value:", bucket_name)

    if not bucket_name:
        print("ERROR: Bucket not found in .env")
        return

    s3 = boto3.client(
        "s3",
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        region_name=region
    )

    s3.upload_file(transformed_path, bucket_name, "tech-news/cleaned_news.csv")
    print(f"SUCCESS: Uploaded to s3://{bucket_name}/tech-news/cleaned_news.csv")


if __name__ == "__main__":
    transform_and_upload()