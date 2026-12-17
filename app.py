
import os
from datetime import timedelta

from flask import Flask
from database.db import init_app
from src.authentication.auth import auth_bp
from src.portfolio.portfolio import portfolio_bp
from src.assessment.assessment import assessment_bp

app = Flask(__name__)

# Session and security configuration
app.config.update(
    SECRET_KEY=os.environ.get("EDUTRACK_SECRET_KEY"),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("EDUTRACK_HTTPS") == "1",
    PERMANENT_SESSION_LIFETIME=timedelta(minutes=30)
)

# Initialize database
init_app(app)

# Register Authentication Blueprint
app.register_blueprint(auth_bp)

# Register Portfolio Blueprint
app.register_blueprint(portfolio_bp)

# Register Assessment Blueprint
app.register_blueprint(assessment_bp)



@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>EduTrack</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    background: #f0f4f8;
                    text-align: center;
                    padding-top: 100px;
                }

                .container {
                    background: white;
                    max-width: 650px;
                    margin: auto;
                    padding: 40px;
                    border-radius: 16px;
                    box-shadow: 0 10px 30px #00000015;
                }

                h1 {
                    color: #2563eb;
                }

                .status {
                    color: #16a34a;
                    font-weight: bold;
                }
            </style>
        </head>

        <body>
            <div class="container">
                <h1>Welcome to EduTrack</h1>
                <h3>Student Portfolio & Assessment Management System</h3>
                <p class="status">Flask Application Running Successfully</p>
                <p>Development Version 0.1.0</p>
            </div>
        </body>
    </html>
    """


if __name__ == "__main__":
    app.run()
