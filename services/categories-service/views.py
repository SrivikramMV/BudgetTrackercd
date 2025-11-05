from flask import Blueprint, jsonify, request

categories_api = Blueprint('categories_api', __name__)


@categories_api.route('/api/categories', methods=['GET'])
def get_categories():
    return jsonify({'message': 'Get all categories - add your backend logic here'})


@categories_api.route('/api/categories', methods=['POST'])
def create_category():
    return jsonify({'message': 'Create category - add your backend logic here'})


@categories_api.route('/api/categories/<int:category_id>', methods=['GET'])
def get_category(category_id):
    return jsonify({'message': f'Get category {category_id} - add your backend logic here'})


@categories_api.route('/api/categories/<int:category_id>', methods=['PUT'])
def update_category(category_id):
    return jsonify({'message': f'Update category {category_id} - add your backend logic here'})


@categories_api.route('/api/categories/<int:category_id>', methods=['DELETE'])
def delete_category(category_id):
    return jsonify({'message': f'Delete category {category_id} - add your backend logic here'})


@categories_api.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'categories-service'})
