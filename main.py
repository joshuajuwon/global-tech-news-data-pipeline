from include.extract_tech_news import extract_tech_news
from include.transform_tech_news import transform_and_upload

def run_pipeline():
    print("Starting pipeline...")

    print("Step 1: Extracting data...")
    extract_tech_news()

    print("Step 2: Transforming and uploading...")
    transform_and_upload()

    print("Pipeline completed successfully!")

if __name__ == "__main__":
    run_pipeline()