import pandas as pd
import boto3
from botocore.exceptions import NoCredentialsError

# ---------- CONFIG ----------
RAW_FILE = "data/raw/ipl_matches.csv"          # input file
CLEANED_FILE = "data/processed/cleaned_matches.csv"  # output file
BUCKET_NAME = "your-s3-bucket-name"            # replace with your S3 bucket
S3_KEY = "processed/cleaned_matches.csv"       # S3 path
AWS_REGION = "ap-south-1"                      # change if needed
# ----------------------------

def clean_data():
    print("📂 Reading raw IPL data...")
    df = pd.read_csv(RAW_FILE)

    # Basic cleaning (you can add more)
    df = df.dropna(subset=["winner", "player_of_match"])
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    print("💾 Saving cleaned data...")
    df.to_csv(CLEANED_FILE, index=False)
    return CLEANED_FILE

def upload_to_s3(file_path, bucket, s3_key):
    print("☁️ Uploading cleaned file to S3...")
    s3 = boto3.client("s3", region_name=AWS_REGION)
    try:
        s3.upload_file(file_path, bucket, s3_key)
        print(f"✅ Upload successful: s3://{bucket}/{s3_key}")
    except FileNotFoundError:
        print("❌ File not found.")
    except NoCredentialsError:
        print("❌ AWS credentials not available.")

if __name__ == "__main__":
    file_path = clean_data()
    upload_to_s3(file_path, BUCKET_NAME, S3_KEY)
