## AWS CLI installation and configuration 

We need AWS CLI because we'll interact with AWS from our Windows development environment.

- [ x ] Install AWS CLI v2.
- [ x ] Verify installation using aws --version.
- [ ] Configure secure authentication. - cli was installed for this 
- [ ] Configure the default AWS region. - says cannot change since it's fixed
- [ x ] Verify account connectivity using STS.


use: `aws configure` to enter `aws access key` and `secret access key` along with `default region` and `output` as json <- done

and verify using `aws sts get-caller-identity` will show userid, account arn <- done

`aws configure list` <- to list creds 

`aws configure set region ap-south-1` <- to set possible mutables