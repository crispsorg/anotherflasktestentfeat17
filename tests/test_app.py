"""Application tests."""


def test_index(client):
    """Test index endpoint."""
    response = client.get('/')
    assert response.status_code == 200
    assert 'message' in response.json


def test_health(client):
    """Test health endpoint."""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json == {'status': 'healthy'}


def test_create_and_get_item(client):
    """Test creating and retrieving an item."""
    # Create item
    item_data = {'name': 'Test Item', 'price': 9.99}
    response = client.post('/items', json=item_data)
    assert response.status_code == 201
    created_item = response.json
    assert created_item['name'] == item_data['name']

    # Get item
    item_id = created_item['id']
    response = client.get(f'/items/{item_id}')
    assert response.status_code == 200
    assert response.json['id'] == item_id


def test_get_nonexistent_item(client):
    """Test getting a nonexistent item."""
    response = client.get('/items/99999')
    assert response.status_code == 404


def test_delete_item(client):
    """Test deleting an item."""
    # Create item first
    response = client.post('/items', json={'name': 'To Delete', 'price': 5.00})
    item_id = response.json['id']

    # Delete it
    response = client.delete(f'/items/{item_id}')
    assert response.status_code == 204

    # Verify it's gone
    response = client.get(f'/items/{item_id}')
    assert response.status_code == 404