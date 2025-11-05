from flask import Blueprint, render_template

main_blueprint = Blueprint('main', __name__, template_folder='templates')
auth_blueprint = Blueprint('auth', __name__, template_folder='templates')
transaction_blueprint = Blueprint('transaction', __name__, template_folder='templates')
category_blueprint = Blueprint('category', __name__, template_folder='templates')
analytics_blueprint = Blueprint('analytics', __name__, template_folder='templates')


@main_blueprint.route('/')
def main():
    return render_template('main/main.html')


@auth_blueprint.route('/register')
def register():
    return render_template('auth/register.html')


@auth_blueprint.route('/login')
def login():
    return render_template('auth/login.html')


@auth_blueprint.route('/account')
def account():
    return render_template('auth/account.html')


@transaction_blueprint.route('/transaction')
def transaction():
    return render_template('transaction/transaction.html')


@category_blueprint.route('/category')
def category():
    return render_template('category/category.html')


@analytics_blueprint.route('/analytics')
def analytics():
    return render_template('analytics/analytics.html')
