"""Flask application factory."""
from flask import Flask, jsonify

from .config import Config


def create_app(config_class=Config):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Register blueprints
    from app.routes import items_bp
    app.register_blueprint(items_bp, url_prefix='/items')

    # Root endpoint
    @app.route('/')
    def index():
        return jsonify({
            'message': 'Welcome to anotherflasktestentfeat17',
            'version': '1.0.0'
        })

    # Health check
    @app.route('/health')
    def health():
        return jsonify({'status': 'healthy'})

    return app
