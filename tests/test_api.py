from fastapi.testclient import TestClient
from services.api_gateway.main import app
from services.processing_service.main import filter_data, aggregate_data

def test_filter():
    assert filter_data([1, -1, None, 5]) == [1, 5]

def test_aggregate():
    result = aggregate_data([1, 2, 3])
    assert result["avg"] == 2
    assert result["min"] == 1
    assert result["max"] == 3

client = TestClient(app)

def test_data_endpoint():
    response = client.get("/data")
    assert response.status_code == 200

    data = response.json()
    assert "raw" in data
    assert "filtered" in data
    assert "aggregated" in data

