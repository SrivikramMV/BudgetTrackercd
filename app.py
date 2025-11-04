from flask import Flask

app = Flask(__name__)


from transaction.views import transaction_blueprint
app.register_blueprint(transaction_blueprint)

from main.views import main_blueprint
app.register_blueprint(main_blueprint)

from auth.views import auth_blueprint
app.register_blueprint(auth_blueprint)

from category.views import category_blueprint
app.register_blueprint(category_blueprint)

from analytics.views import analytics_blueprint
app.register_blueprint(analytics_blueprint)


if __name__ == '__main__':
    app.run()
