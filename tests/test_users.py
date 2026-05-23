import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_users():
    response = requests.get(BASE_URL + "/users")

    assert response.status_code == 200