from fastapi.testclient import TestClient       # send http req to fastapi app w/o uvicorn
from app.main import app                            # my fastpai app

client = TestClient(app)

def test_health():
    response = client.get("/health")        # GET req to health (calling health_check() func)

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
