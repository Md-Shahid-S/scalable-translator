from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_read_main():
    """Test if the root endpoint is alive"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Translation API is running. Go to /docs for Swagger UI."}

def test_health_check():
    """Test the health check used by Docker/Render"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_translation_empty_text():
    """Test validation: Should fail if text is empty"""
    response = client.post("/translate", json={"text": ""})
    # Our Pydantic schema validator should catch this (422 Unprocessable Entity)
    assert response.status_code == 422