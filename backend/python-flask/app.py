from flask import Flask
from flask_cors import CORS
from routes.auth import auth_bp
from routes.user import user_bp
from routes.admin import admin_bp
from routes.public import public_bp

app = Flask(__name__)
CORS(app)

# Register route modules
app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(public_bp)

if __name__ == "__main__":
    from config import PORT
    app.run(debug=True, port=PORT)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(debug=True, port=port)