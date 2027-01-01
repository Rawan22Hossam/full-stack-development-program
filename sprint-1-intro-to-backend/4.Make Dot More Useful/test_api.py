import requests

url = 'http://localhost:5000/contact'
data = {'name': 'Jane Doe', 'phone': '555-1234', 'message': 'Hello there'}

try:
    r = requests.post(url, data=data)
    print(f"Status: {r.status_code}")
    print(f"Location header: {r.headers.get('Location', 'no-location')}")
except requests.exceptions.ConnectionError:
    print("Connection refused — is the Flask server running? Start it with 'py app.py'")
