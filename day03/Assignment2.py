def aws_resource(instance_id, instance_type, region, environment):
    return {
        "Instance_ID": instance_id,
        "Instance_Type": instance_type,
        "Region": region,
        "Environment": environment
    }


# Example
resource = aws_resource(
    "i-123456789",
    "t3.medium",
    "ap-south-1",
    "Production"
)

print(resource)