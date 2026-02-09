from flask import Flask, jsonify, send_from_directory, request
from flask_cors import CORS
import sys
import os

# Add backend directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from database.db import initialize_database
from router import register_routes

# Get the absolute paths for static and template directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, 'frontend')

def create_app():
    """Create and configure the Flask application"""
    app = Flask(
        __name__,
        static_folder=os.path.join(FRONTEND_DIR, 'css'),
        static_url_path='/css'
    )
    
    # Configure CORS to allow frontend requests
    CORS(app, resources={
        r"/api/*": {
            "origins": "*",
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type"]
        }
    })
    
    # Initialize database
    try:
        initialize_database()
    except Exception as e:
        print(f"Database initialization error: {e}")
    
    # Register API routes
    register_routes(app)
    
    # Serve static CSS files
    @app.route('/css/<path:filename>')
    def serve_css(filename):
        return send_from_directory(os.path.join(FRONTEND_DIR, 'css'), filename)
    
    # Serve JavaScript files
    @app.route('/js/<path:filename>')
    def serve_js(filename):
        return send_from_directory(os.path.join(FRONTEND_DIR, 'js'), filename)
    
    # Serve HTML pages
    @app.route('/')
    def serve_index():
        return send_from_directory(os.path.join(FRONTEND_DIR, 'pages'), 'index.html')
    
    @app.route('/<page>')
    def serve_page(page):
        # Allow requests with or without the .html suffix (e.g. /rooms and /rooms.html)
        filename = page if page.endswith('.html') else f'{page}.html'
        return send_from_directory(os.path.join(FRONTEND_DIR, 'pages'), filename)
    
    return app

if __name__ == '__main__':
    print('\n' + '='*50)
    print('Hotel Management System - Starting Server')
    print('='*50)
    print('Running on: http://localhost:5000')
    print('API Base URL: http://localhost:5000/api')
    print('='*50 + '\n')
    
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
