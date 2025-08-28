from flask import Flask, request, redirect, session, url_for
import random
import string

from routes import register_routes
app = Flask(__name__)
app.secret_key = 'super-secret-key-for-demo'

# Initialize in-memory database (from models)
from models import db  # Make sure models.py defines 'db'
db.initialize()

# Register all routes
register_routes(app)

if __name__ == '__main__':
    print("SpendSync server is running!")
    print("Open your browser and go to: http://127.0.0.1:5000")
    app.run(debug=True)
