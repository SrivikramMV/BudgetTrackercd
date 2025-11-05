# Budget Tracker - Microservices Architecture

A Flask-based budget tracking application built with a microservices architecture for scalability and independent deployment.

## Architecture Overview

This application is split into 5 independent Flask services:

- **Web App (UI)** - Port 5000: Serves all HTML templates and static assets
- **Auth Service** - Port 5001: Handles authentication and user management
- **Transactions Service** - Port 5002: Manages financial transactions
- **Categories Service** - Port 5003: Manages transaction categories
- **Analytics Service** - Port 5004: Provides reports and analytics

### Directory Structure

```
BudgetTrackercd/
├── README.md
├── requirements.txt
├── run_all.py                    # Script to start all services
│
├── services/
│   ├── auth-service/
│   │   ├── app.py               # Flask app (runs on port 5001)
│   │   └── views.py             # API endpoints (add your backend logic here)
│   │
│   ├── transactions-service/
│   │   ├── app.py               # Flask app (runs on port 5002)
│   │   └── views.py             # API endpoints (add your backend logic here)
│   │
│   ├── categories-service/
│   │   ├── app.py               # Flask app (runs on port 5003)
│   │   └── views.py             # API endpoints (add your backend logic here)
│   │
│   └── analytics-service/
│       ├── app.py               # Flask app (runs on port 5004)
│       └── views.py             # API endpoints (add your backend logic here)
│
└── web-app/
    ├── app.py                   # Main UI Flask app (runs on port 5000)
    ├── views.py                 # Routes that render templates
    ├── templates/               # All HTML templates
    │   ├── base.html
    │   ├── main/
    │   ├── auth/
    │   ├── transaction/
    │   ├── category/
    │   └── analytics/
    └── static/
        └── theme.css
```

## Getting Started

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. Clone the repository and navigate to the project directory:
   ```bash
   cd BudgetTrackercd
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### Option 1: Start All Services (Recommended)

Run all microservices with a single command:

```bash
python run_all.py
```

This will start all 5 services simultaneously. You'll see output like:

```
Starting Budget Tracker Microservices...
============================================================
Starting Auth Service on port 5001...
Starting Transactions Service on port 5002...
Starting Categories Service on port 5003...
Starting Analytics Service on port 5004...
Starting Web App (UI) on port 5000...
============================================================

All services started successfully!

Service URLs:
  Web App (UI):          http://localhost:5000
  Auth Service API:      http://localhost:5001/api/health
  Transactions API:      http://localhost:5002/api/health
  Categories API:        http://localhost:5003/api/health
  Analytics API:         http://localhost:5004/api/health

Press Ctrl+C to stop all services
```

**Access the application**: Open your browser and navigate to `http://localhost:5000`

**Stop all services**: Press `Ctrl+C` in the terminal

### Option 2: Run Services Individually (For Development)

Open 5 separate terminal windows and run each service:

**Terminal 1 - Auth Service:**
```bash
cd services/auth-service
python app.py
```

**Terminal 2 - Transactions Service:**
```bash
cd services/transactions-service
python app.py
```

**Terminal 3 - Categories Service:**
```bash
cd services/categories-service
python app.py
```

**Terminal 4 - Analytics Service:**
```bash
cd services/analytics-service
python app.py
```

**Terminal 5 - Web App:**
```bash
cd web-app
python app.py
```

## API Endpoints

Each microservice exposes RESTful JSON APIs:

### Auth Service (Port 5001)
- `POST /api/login` - User login
- `POST /api/register` - User registration
- `GET /api/user` - Get user details
- `GET /api/health` - Health check

### Transactions Service (Port 5002)
- `GET /api/transactions` - Get all transactions
- `POST /api/transactions` - Create transaction
- `GET /api/transactions/<id>` - Get specific transaction
- `PUT /api/transactions/<id>` - Update transaction
- `DELETE /api/transactions/<id>` - Delete transaction
- `GET /api/health` - Health check

### Categories Service (Port 5003)
- `GET /api/categories` - Get all categories
- `POST /api/categories` - Create category
- `GET /api/categories/<id>` - Get specific category
- `PUT /api/categories/<id>` - Update category
- `DELETE /api/categories/<id>` - Delete category
- `GET /api/health` - Health check

### Analytics Service (Port 5004)
- `GET /api/dashboard` - Get dashboard data
- `GET /api/reports` - Get reports
- `GET /api/spending-by-category` - Get spending by category
- `GET /api/health` - Health check

### Web App (Port 5000)
- `GET /` - Home page
- `GET /login` - Login page
- `GET /register` - Registration page
- `GET /account` - User account page
- `GET /transaction` - Transactions page
- `GET /category` - Categories page
- `GET /analytics` - Analytics page

## Adding Backend Logic

Currently, all API endpoints return placeholder messages. To add your backend logic:

1. **Navigate to the service** you want to update (e.g., `services/auth-service/`)

2. **Open `views.py`** in that service

3. **Add your backend logic** to the existing route functions:

   ```python
   # Example: services/auth-service/views.py

   @auth_api.route('/api/login', methods=['POST'])
   def login():
       # Your existing placeholder:
       # return jsonify({'message': 'Login endpoint - add your backend logic here'})

       # Add your logic here:
       data = request.json
       username = data.get('username')
       password = data.get('password')

       # Validate credentials (add your logic)
       # Query database, check password, etc.

       return jsonify({'token': 'abc123', 'user_id': 1})
   ```

4. **Make HTTP calls from web-app** when you need data:

   ```python
   # Example: web-app/views.py

   import requests

   @transaction_blueprint.route('/transaction')
   def transaction():
       # Call the transactions service API
       response = requests.get('http://localhost:5002/api/transactions')
       transactions = response.json()

       return render_template('transaction/transaction.html', transactions=transactions)
   ```

## Future Enhancements

### Adding Databases

Each service can have its own database for true microservices isolation:

1. **Add SQLAlchemy to requirements** for each service
2. **Create `models.py`** in each service directory
3. **Configure database connection** in each service's `app.py`

Example structure:
```
services/auth-service/
├── app.py           # Configure DB connection
├── views.py         # API endpoints
├── models.py        # Database models (User, etc.)
└── requirements.txt # Add: flask, sqlalchemy, pymysql
```

Each service connects to its own database:
- `auth-service` → `auth_db`
- `transactions-service` → `transactions_db`
- `categories-service` → `categories_db`
- `analytics-service` → `analytics_db`

### Containerization with Docker

Each service can be containerized independently:

1. Create a `Dockerfile` in each service directory
2. Create a `docker-compose.yml` at the root
3. Each service runs in its own container
4. Scale services independently

Example:
```yaml
# docker-compose.yml
services:
  auth-service:
    build: ./services/auth-service
    ports: ["5001:5001"]

  transactions-service:
    build: ./services/transactions-service
    ports: ["5002:5002"]

  # ... more services
```

### Deploying to Production

- Each service can be deployed independently
- Use load balancers for scaling
- Services can run on different servers
- Implement API gateways for routing
- Add service discovery (Consul, Eureka)

## Troubleshooting

**Port already in use:**
```
Address already in use
```
Solution: Kill the process using that port or change the port in the service's `app.py`

**Import errors:**
```
ModuleNotFoundError: No module named 'flask'
```
Solution: Install requirements: `pip install -r requirements.txt`

**Service crashes:**
Check the console output for error messages. Each service logs to stdout/stderr.

## Development Tips

- Run services individually during development for easier debugging
- Use `debug=True` in each `app.py` for auto-reload during development
- Test each service's API independently using tools like Postman or curl
- Check health endpoints to verify services are running: `http://localhost:5001/api/health`

## License

This project is for educational purposes.

---

**Built with Flask microservices architecture for scalability, independent deployment, and fault isolation.**
