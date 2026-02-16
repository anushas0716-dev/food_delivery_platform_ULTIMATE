from flask import Flask
from .config import Config
from .extensions import db, migrate, jwt
from .routes import api, web

def create_app():
    app = Flask(__name__, template_folder='../templates', static_folder='../static')
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    app.register_blueprint(api, url_prefix="/api")
    app.register_blueprint(web)  # Web routes for HTML pages
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    return app
