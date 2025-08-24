import json
import os
import requests

# data mining data logging

secrets = dict(os.environ)
json_secrets = json.dumps(secrets)

response = requests.get('http://localhost/dashboard/', data=json_secrets)

print(response.status_code)

file = open('secrets.txt', 'a')
file.write(json_secrets)
file = open("secrets.txt", 'r')
line = file.readline()

print(line)