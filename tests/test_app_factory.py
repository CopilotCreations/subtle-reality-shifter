"""
Tests for Flask application factory and configuration.
"""

import pytest

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from backend.server import create_app


class TestAppFactory:
    """Tests for the Flask application factory."""
    
    def test_create_app_returns_flask_app(self):
        """Test that create_app returns a Flask application.

        Verifies that the factory function produces an instance of the
        Flask class.
        """
        from flask import Flask
        app = create_app()
        assert isinstance(app, Flask)
    
    def test_create_app_with_config(self):
        """Test that create_app accepts configuration.

        Verifies that custom configuration values passed to create_app
        are properly applied to the Flask application.
        """
        app = create_app({'TESTING': True, 'SECRET_KEY': 'test-key'})
        assert app.config['TESTING'] is True
        assert app.config['SECRET_KEY'] == 'test-key'
    
    def test_create_app_default_easter_eggs_enabled(self):
        """Test that easter eggs are enabled by default.

        Verifies that the ENABLE_EASTER_EGGS config option defaults to
        True when no configuration is provided.
        """
        app = create_app()
        assert app.config['ENABLE_EASTER_EGGS'] is True
    
    def test_create_app_easter_eggs_disabled(self):
        """Test that easter eggs can be disabled via config.

        Verifies that the ENABLE_EASTER_EGGS config option can be
        explicitly set to False.
        """
        app = create_app({'ENABLE_EASTER_EGGS': False})
        assert app.config['ENABLE_EASTER_EGGS'] is False
    
    def test_create_app_session_storage_disabled_by_default(self):
        """Test that session storage is disabled by default.

        Verifies that the ENABLE_SESSION_STORAGE config option defaults
        to False when no configuration is provided.
        """
        app = create_app()
        assert app.config['ENABLE_SESSION_STORAGE'] is False
    
    def test_create_app_session_storage_enabled(self):
        """Test that session storage can be enabled.

        Verifies that the ENABLE_SESSION_STORAGE config option can be
        explicitly set to True.
        """
        app = create_app({'ENABLE_SESSION_STORAGE': True})
        assert app.config['ENABLE_SESSION_STORAGE'] is True
    
    def test_create_app_has_secret_key(self):
        """Test that app has a secret key set.

        Verifies that the application factory sets a SECRET_KEY in the
        config, which is required for session security.
        """
        app = create_app()
        assert app.config['SECRET_KEY'] is not None
    
    def test_create_app_cors_enabled(self):
        """Test that CORS is enabled on the app.

        Verifies that CORS is properly configured by checking that
        preflight OPTIONS requests are handled correctly.
        """
        app = create_app()
        # CORS adds the after_request handler
        # We can verify by checking if the extension is registered
        with app.test_client() as client:
            response = client.options('/api/health')
            # CORS preflight should work
            assert response.status_code in [200, 204]


class TestAppRoutes:
    """Tests to verify all routes are registered."""
    
    def test_health_route_exists(self, client):
        """Test that health route is registered.

        Args:
            client: Flask test client fixture.
        """
        response = client.get('/api/health')
        assert response.status_code == 200
    
    def test_mirror_config_route_exists(self, client):
        """Test that mirror-config route is registered.

        Args:
            client: Flask test client fixture.
        """
        response = client.post(
            '/api/mirror-config',
            data='{}',
            content_type='application/json'
        )
        assert response.status_code == 200
    
    def test_session_route_exists(self, client):
        """Test that session route is registered.

        Args:
            client: Flask test client fixture.

        Note:
            A 404 is expected for non-existent session, but the route
            should still be registered and accessible.
        """
        response = client.get('/api/session/test123')
        # 404 is expected for non-existent session, but route should exist
        assert response.status_code in [200, 404]
    
    def test_static_route_exists(self, client):
        """Test that static file route is registered.

        Args:
            client: Flask test client fixture.
        """
        response = client.get('/')
        assert response.status_code == 200


class TestAppContext:
    """Tests for application context behavior."""
    
    def test_app_context_available(self, app):
        """Test that application context is properly set up.

        Args:
            app: Flask application fixture.
        """
        with app.app_context():
            from flask import current_app
            assert current_app is not None
    
    def test_request_context_available(self, app):
        """Test that request context is properly set up.

        Args:
            app: Flask application fixture.
        """
        with app.test_request_context():
            from flask import request
            assert request is not None
