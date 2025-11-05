from flask import Flask
from views import main_blueprint, auth_blueprint, transaction_blueprint, category_blueprint, analytics_blueprint

app = Flask(__name__)

app.register_blueprint(main_blueprint)
app.register_blueprint(auth_blueprint)
app.register_blueprint(transaction_blueprint)
app.register_blueprint(category_blueprint)
app.register_blueprint(analytics_blueprint)

if __name__ == '__main__':
    app.run(port=5000, debug=True)
