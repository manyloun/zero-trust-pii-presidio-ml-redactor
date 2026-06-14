from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_pii_endpoint():
    response = client.post("/test-pii", json={
        "text": "Falcon Ridge is behind schedule. Customer ID CUST-123456."
    })

    assert response.status_code == 200
    data = response.json()

    entity_types = {item["entity_type"] for item in data["analysis"]}

    assert "PROJECT_NAME" in entity_types
    assert "CUSTOMER_ID" in entity_types
