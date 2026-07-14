import requests

def test_get_single_post():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

    # Check the server responded successfully
    assert response.status_code == 200

    # Check the actual data content
    data = response.json()
    assert data["id"] == 1
    assert "title" in data
def test_create_post():
    new_post = {
        "title": "Learning automation testing",
        "body": "This is my first API test creating data",
        "userId": 1
    }

    response = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post)

    assert response.status_code == 201

    data = response.json()
    assert data["title"] == "Learning automation testing"
    assert "id" in data  # the server should assign a new ID to what we created