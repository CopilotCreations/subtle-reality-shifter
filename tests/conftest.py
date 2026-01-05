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
    """Create and configure a test application instance.

    Creates a Flask application configured for testing with easter eggs
    and session storage enabled.

    Yields:
        Flask: A configured Flask application instance for testing.
    """
    app = create_app({
        'TESTING': True,
        'ENABLE_EASTER_EGGS': True,
        'ENABLE_SESSION_STORAGE': True,
        'SECRET_KEY': 'test-secret-key'
    })
    
    yield app


@pytest.fixture
def client(app):
    """Create a test client for the application.

    Args:
        app: The Flask application fixture.

    Returns:
        FlaskClient: A test client for making HTTP requests to the application.
    """
    return app.test_client()


@pytest.fixture
def runner(app):
    """Create a test CLI runner for the application.

    Args:
        app: The Flask application fixture.

    Returns:
        FlaskCliRunner: A CLI runner for testing Flask CLI commands.
    """
    return app.test_cli_runner()


@pytest.fixture
def sample_user_params():
    """Provide sample user parameters for testing.

    Simulates a standard desktop user in the America/New_York timezone
    with a 1920x1080 screen resolution.

    Returns:
        dict: A dictionary containing timezone, screenWidth, screenHeight,
            and userAgent keys for a desktop user.
    """
    return {
        'timezone': 'America/New_York',
        'screenWidth': 1920,
        'screenHeight': 1080,
        'userAgent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) TestBrowser/1.0'
    }


@pytest.fixture
def mobile_user_params():
    """Provide mobile user parameters for testing.

    Simulates a mobile iPhone user in the Europe/London timezone
    with a 375x812 screen resolution typical of iPhone X and similar models.

    Returns:
        dict: A dictionary containing timezone, screenWidth, screenHeight,
            and userAgent keys for a mobile user.
    """
    return {
        'timezone': 'Europe/London',
        'screenWidth': 375,
        'screenHeight': 812,
        'userAgent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) TestMobile/1.0'
    }


@pytest.fixture
def night_user_params():
    """Provide user parameters simulating night time.

    Simulates a desktop user in the UTC timezone with a 1440x900 screen
    resolution for testing time-based behaviors.

    Returns:
        dict: A dictionary containing timezone, screenWidth, screenHeight,
            and userAgent keys for testing night time scenarios.
    """
    return {
        'timezone': 'UTC',  # We'll test with UTC at various times
        'screenWidth': 1440,
        'screenHeight': 900,
        'userAgent': 'TestBrowser/1.0'
    }
