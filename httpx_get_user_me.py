import httpx

login_payload = {
    "email": "user456@example.com",
    "password": "123456"
}

login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=login_payload)
login_response_data = login_response.json()

access_token = login_response_data["token"]["accessToken"]

headers = {
    "Authorization": f"Bearer {access_token}"
}

me_response = httpx.get("http://localhost:8000/api/v1/users/me", headers=headers)
me_response_data = me_response.json()

print("Get user me data:", me_response_data)
print("Get user me status code:", me_response.status_code)
