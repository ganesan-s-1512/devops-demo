
from app import app

def test_home():
    tester = app.test_client()
    response = tester.get("/")

    assert response.status_code == 200
    assert b"Hello v2 from render" in response.data
