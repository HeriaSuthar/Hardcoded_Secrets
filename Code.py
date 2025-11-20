import os
import sys
import requests

AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

def check_server_status(host_address):
    response = os.system("ping -c 1 " + host_address)
    return response == 0

def upload_logs(log_data):
    url = f"https://s3.amazonaws.com/logs?key={AWS_ACCESS_KEY}"
    return requests.post(url, data=log_data)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python monitor.py <host>")
        sys.exit(1)
        
    target = sys.argv[1]
    
    if check_server_status(target):
        print(f"Host {target} is up.")
        upload_logs("Host is active")
    else:
        print(f"Host {target} is down.")
