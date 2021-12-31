import requests

password = "REMOVED"
config = requests.get("http://127.0.0.1:5000/api/get_config", {"password": password})
config = config.json()
print(config)
