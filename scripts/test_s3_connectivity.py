from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

from app.adapters.aws.config import s3_client, S3_BUCKET_NAME

def main() -> None:

    if not S3_BUCKET_NAME:
        raise RuntimeError("S3_BUCKET_NAME not found in env variables")

    object_key = f"connectivity_test/{uuid4().hex}.txt"
    content = b"temporary s3 connectivity test. \n"
    uploaded = False

    with TemporaryDirectory() as temp_dir:
        source_path = Path(temp_dir) / "test.txt"
        downloaded_path = Path(temp_dir) / "downloaded.txt"
        source_path.write_bytes(content)

        try:
            #what this line does is to upload the file located at source_path to the S3 bucket specified by S3_BUCKET_NAME, using the object_key as the key for the uploaded object.
            s3_client.upload_file(
                str(source_path),
                S3_BUCKET_NAME,
                object_key,
            )
            uploaded = True 

            #what this line does is to check if the object exists in the S3 bucket by retrieving its metadata. If the object does not exist, it will raise a ClientError.
            s3_client.head_object(Bucket=S3_BUCKET_NAME, Key=object_key) 

            #what this line does is to download the object from the S3 bucket specified by S3_BUCKET_NAME, using the object_key as the key for the object to be downloaded. The downloaded file will be saved at the path specified by downloaded_path.
            s3_client.download_file(
                S3_BUCKET_NAME,
                object_key,
                str(downloaded_path),
            )

            if downloaded_path.read_bytes() != content:
                raise RuntimeError("Downloaded content does not match uploaded content")

            print("S3 upload and download verified.")
        finally:
            if uploaded:
                s3_client.delete_object(Bucket=S3_BUCKET_NAME, Key=object_key)
                print("Temporary object deleted from S3.")

if __name__ == "__main__":
    main()


