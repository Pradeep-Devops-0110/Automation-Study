
ec2_instances = {
        "instance_id": "i-001",
        "name": "web-server-01",
        "state": "running",
        "environment": "production"
  } 

ec2_instances["state"]="stopped"

print(ec2_instances["state"]) 
