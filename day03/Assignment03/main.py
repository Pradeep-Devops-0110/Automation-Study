# main.py

from aws import aws_resource

resource = aws_resource(
    "i-123456789",
    "t3.medium",
    "ap-south-1",
    "Production"
)

print(resource)