def test_health(api_client):
    response = api_client.get("/health")
    assert response.status_code == 200
    assert response.json()["model_loaded"] is True

def test_country_prediction(api_client):
    response = api_client.get("/predict", params={"country": "India", "horizon": 3})
    assert response.status_code == 200
    assert len(response.json()["predictions"]) == 3

def test_all_country_prediction(api_client):
    response = api_client.get("/predict", params={"country": "all", "horizon": 2})
    assert response.status_code == 200
    assert len(response.json()["predictions"]) == 2

def test_unknown_country(api_client):
    assert api_client.get("/predict", params={"country": "Atlantis"}).status_code == 404

def test_metrics_endpoint(api_client):
    api_client.get("/health")
    response = api_client.get("/metrics")
    assert response.status_code == 200
    assert response.json()["requests"] >= 1
