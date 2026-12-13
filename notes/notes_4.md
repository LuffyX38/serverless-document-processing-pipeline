Amazon S3

Stores original uploaded documents and converted output documents.


- [ x ] Create an S3 bucket.
- [ x ] Use the same AWS region as our other services.
- [ x ] Enable Block Public Access.
- [ x ] Enable server-side encryption.
- [ x ] Keep bucket versioning disabled initially to avoid unnecessary storage costs.
- [  ] Create a logical folder structure. - Not yet, but that's intentional.


## check bucket access 
aws s3api head-bucket amzn-s3-adz-first-bucket

## check bucket location
aws s3api get-bucket-location --bucket amzn-s3-adz-first-bucket

## check bucket public access
aws s3api get-public-access-block --bucket amzn-s3-adz-first-bucket