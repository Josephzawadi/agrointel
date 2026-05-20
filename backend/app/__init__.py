from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate
from flask_cors import CORS
from config import Config

db = SQLAlchemy()
jwt = JWTManager()
migrate = Migrate()


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    CORS(app)

    # Import models
    from app.models.user_model import User
    from app.models.farm_model import Farm
    from app.models.crop_model import Crop

    # Import blueprints
    from app.routes.auth_routes import auth_bp
    from app.routes.farm_routes import farm_bp
    from app.routes.crop_routes import crop_bp

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(farm_bp)
    app.register_blueprint(crop_bp)

    @app.route("/")
    def home():
        return {
            "message": "AgroIntel API Running"
        }

    return app