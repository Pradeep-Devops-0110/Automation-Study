# aws.py

def aws_resource(instance_id, instance_type, region, environment):
    return {
        "Instance_ID": instance_id,
        "Instance_Type": instance_type,
        "Region": region,
        "Environment": environment
    }