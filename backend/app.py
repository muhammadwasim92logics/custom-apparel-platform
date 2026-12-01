import os
import secrets

from flask import Flask
from backend.urls import register_routes

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static",
    static_url_path="/static",
)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)
debug = os.environ.get("FLASK_DEBUG", "").strip().lower() in {"1", "true", "yes"}
register_routes(app)

if __name__ == "__main__":
    app.run(debug=debug, port=5000)
