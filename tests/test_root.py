from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_get_root_status_code():
    response = client.get("/")

    assert response.status_code == 200


def test_get_root_json():
    response = client.get("/")

    assert response.json() == {'message': 'Todo API'}