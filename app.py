from curl_cffi import requests
import json

# Define the URL of the API endpoint
API_URL = "https://reqres.in/api/login"

# Peticion

response = requests.get(API_URL, impersonate="chrome120")

print(f"Status Code: {response.status_code}")

# # Define Headers

# HEADERS = {
#     'Content-Type': 'application/json',
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
# }

# # Define the payload with user credentials

# payload = {
#     "email": "eve.holt@reqres.in",
#     "password": "cityslicka"
# }

# # Make the POST request to the API endpoint

# print("Sending POST request to the API {API_URL}")

# response = requests.post(API_URL, headers=HEADERS, json=payload)

# # Check if the request was successful
# if response.status_code == 200:
#     print("Request was successful.")
#     # Parse the JSON response
#     data = response.json()
#     token = data.get("token")
#     print(f"Received token: {token}")
# else:
#     print(f"Request failed with status code: {response.status_code}")
#     print(f"Response: {response.text}")