"""Items routes."""
from flask import Blueprint, jsonify, request, abort

from app.models.item import Item, items_db, get_next_id

bp = Blueprint('items', __name__)


@bp.route('', methods=['GET'])
def get_items():
    """Get all items."""
    return jsonify(list(items_db.values()))


@bp.route('/<int:item_id>', methods=['GET'])
def get_item(item_id: int):
    """Get a specific item."""
    item = items_db.get(item_id)
    if item is None:
        abort(404, description='Item not found')
    return jsonify(item)


@bp.route('', methods=['POST'])
def create_item():
    """Create a new item."""
    data = request.get_json()

    if not data or 'name' not in data or 'price' not in data:
        abort(400, description='Name and price are required')

    item_id = get_next_id()
    item: Item = {
        'id': item_id,
        'name': data['name'],
        'description': data.get('description', ''),
        'price': float(data['price'])
    }

    items_db[item_id] = item
    return jsonify(item), 201


@bp.route('/<int:item_id>', methods=['DELETE'])
def delete_item(item_id: int):
    """Delete an item."""
    if item_id not in items_db:
        abort(404, description='Item not found')

    del items_db[item_id]
    return '', 204


@bp.errorhandler(400)
def bad_request(error):
    return jsonify({'error': str(error.description)}), 400


@bp.errorhandler(404)
def not_found(error):
    return jsonify({'error': str(error.description)}), 404