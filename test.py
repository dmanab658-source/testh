import requests

url = "https://manabdev.me/api"

res = requests.get(url)

print("Status Code:", res.status_code) 
print("\nHeaders:\n", res.headers)
