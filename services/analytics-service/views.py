from flask import Blueprint, jsonify, request

analytics_api = Blueprint('analytics_api', __name__)


@analytics_api.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    return jsonify({'message': 'Get dashboard data - add your backend logic here'})


@analytics_api.route('/api/reports', methods=['GET'])
def get_reports():
    return jsonify({'message': 'Get reports - add your backend logic here'})


@analytics_api.route('/api/spending-by-category', methods=['GET'])
def spending_by_category():
    return jsonify({'message': 'Get spending by category - add your backend logic here'})


@analytics_api.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'analytics-service'})
