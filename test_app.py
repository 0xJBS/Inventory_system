






import pytest
from unittest.mock import patch
from app import app, inventory

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_all_inventory(client):
    res = client.get('/inventory')
    assert res.status_code == 200
    assert len(res.json) >= 2

def test_get_single_item(client):
    res = client.get('/inventory/1')
    assert res.status_code == 200
    assert res.json['product_name'] == "Organic Almond Milk"

def test_get_item_not_found(client):
    res = client.get('/inventory/999')
    assert res.status_code == 404

def test_add_item(client):
    new_item = {"product_name": "Test Tea", "quantity": 10, "price": 1.99}
    res = client.post('/inventory', json=new_item)
    assert res.status_code == 201
    assert res.json['product_name'] == "Test Tea"

def test_update_item(client):
    update_data = {"price": 4.50, "quantity": 30}
    res = client.patch('/inventory/1', json=update_data)
    assert res.status_code == 200
    assert res.json['price'] == 4.50
    assert res.json['quantity'] == 30

def test_delete_item(client):
    res = client.delete('/inventory/2')
    assert res.status_code == 200
    get_res = client.get('/inventory/2')
    assert get_res.status_code == 404

@patch('external_api.requests.get')
def test_external_api_mock(mock_get, client):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Mock Oats",
            "brands": "Mock Brand",
            "ingredients_text": "Oats, Water"
        }
    }
    res = client.get('/lookup/12345678')
    assert res.status_code == 200
    assert res.json['brand'] == "Mock Brand"