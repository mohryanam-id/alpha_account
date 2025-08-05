from fastapi.testclient import TestClient
from account.main import app

client = TestClient(app)

def test_hello_world():
    response = client.get("/ping")
    assert response.status_code == 200
    assert response.json() == {
        "message": "pong"
    }



