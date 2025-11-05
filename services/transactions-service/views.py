from flask import Blueprint, jsonify, request

transactions_api = Blueprint('transactions_api', __name__)


@transactions_api.route('/api/transactions', methods=['GET'])
def get_transactions():
    return jsonify({'message': 'Get all transactions - add your backend logic here'})


@transactions_api.route('/api/transactions', methods=['POST'])
def create_transaction():
    return jsonify({'message': 'Create transaction - add your backend logic here'})


@transactions_api.route('/api/transactions/<int:transaction_id>', methods=['GET'])
def get_transaction(transaction_id):
    return jsonify({'message': f'Get transaction {transaction_id} - add your backend logic here'})


@transactions_api.route('/api/transactions/<int:transaction_id>', methods=['PUT'])
def update_transaction(transaction_id):
    return jsonify({'message': f'Update transaction {transaction_id} - add your backend logic here'})


@transactions_api.route('/api/transactions/<int:transaction_id>', methods=['DELETE'])
def delete_transaction(transaction_id):
    return jsonify({'message': f'Delete transaction {transaction_id} - add your backend logic here'})


@transactions_api.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'transactions-service'})
