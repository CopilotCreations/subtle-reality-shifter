"""
Pytest configuration and fixtures for The Mirror Web tests.
"""

import os
import sys

import pytest

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from backend.server import create_app


@pytest.fixture
def app():
    """Create and configure a test application instance."""
    app = create_app({
        'TESTING': True,
        'ENABLE_EASTER_EGGS': True,
        'ENABLE_SESSION_STORAGE': True,
        'SECRET_KEY': 'test-secret-key'
    })
    
    yield app


@pytest.fixture
def client(app):
    """Create a test client for the application."""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Create a test CLI runner for the application."""
    return app.test_cli_runner()


@pytest.fixture
def sample_user_params():
    """Provide sample user parameters for testing."""
    return {
        'timezone': 'America/New_York',
        'screenWidth': 1920,
        'screenHeight': 1080,
        'userAgent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) TestBrowser/1.0'
    }


@pytest.fixture
def mobile_user_params():
    """Provide mobile user parameters for testing."""
    return {
        'timezone': 'Europe/London',
        'screenWidth': 375,
        'screenHeight': 812,
        'userAgent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) TestMobile/1.0'
    }


@pytest.fixture
def night_user_params():
    """Provide user parameters simulating night time."""
    return {
        'timezone': 'UTC',  # We'll test with UTC at various times
        'screenWidth': 1440,
        'screenHeight': 900,
        'userAgent': 'TestBrowser/1.0'
    }
