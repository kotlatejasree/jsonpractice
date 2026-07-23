import requests
api_url = "http://localhost:3000/employees"
data=requests.get(api_url).json()
print(data)
