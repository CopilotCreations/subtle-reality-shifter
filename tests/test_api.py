"""
Tests for the Flask API endpoints.
"""

import json

import pytest


class TestHealthEndpoint:
    """Tests for the /api/health endpoint."""
    
    def test_health_check_returns_200(self, client):
        """Test that health check returns 200 status.

        Args:
            client: Flask test client fixture.
        """
        response = client.get('/api/health')
        assert response.status_code == 200
    
    def test_health_check_returns_healthy_status(self, client):
        """Test that health check returns healthy status in response.

        Args:
            client: Flask test client fixture.
        """
        response = client.get('/api/health')
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
    
    def test_health_check_includes_version(self, client):
        """Test that health check includes version information.

        Args:
            client: Flask test client fixture.
        """
        response = client.get('/api/health')
        data = json.loads(response.data)
        assert 'version' in data
        assert data['version'] == '1.0.0'
    
    def test_health_check_includes_timestamp(self, client):
        """Test that health check includes timestamp.

        Args:
            client: Flask test client fixture.
        """
        response = client.get('/api/health')
        data = json.loads(response.data)
        assert 'timestamp' in data


class TestMirrorConfigEndpoint:
    """Tests for the /api/mirror-config endpoint."""
    
    def test_mirror_config_returns_200(self, client, sample_user_params):
        """Test that mirror config endpoint returns 200.

        Args:
            client: Flask test client fixture.
            sample_user_params: Sample user parameters fixture.
        """
        response = client.post(
            '/api/mirror-config',
            data=json.dumps(sample_user_params),
            content_type='application/json'
        )
        assert response.status_code == 200
    
    def test_mirror_config_returns_session_id(self, client, sample_user_params):
        """Test that mirror config returns a session ID.

        Args:
            client: Flask test client fixture.
            sample_user_params: Sample user parameters fixture.
        """
        response = client.post(
            '/api/mirror-config',
            data=json.dumps(sample_user_params),
            content_type='application/json'
        )
        data = json.loads(response.data)
        assert 'sessionId' in data
        assert len(data['sessionId']) == 16
    
    def test_mirror_config_returns_config_object(self, client, sample_user_params):
        """Test that mirror config returns a config object.

        Args:
            client: Flask test client fixture.
            sample_user_params: Sample user parameters fixture.
        """
        response = client.post(
            '/api/mirror-config',
            data=json.dumps(sample_user_params),
            content_type='application/json'
        )
        data = json.loads(response.data)
        assert 'config' in data
        config = data['config']
        
        # Verify all expected sections exist
        assert 'colors' in config
        assert 'typography' in config
        assert 'layout' in config
        assert 'content' in config
        assert 'animations' in config
        assert 'metadata' in config
    
    def test_mirror_config_returns_timestamp(self, client, sample_user_params):
        """Test that mirror config returns a timestamp.

        Args:
            client: Flask test client fixture.
            sample_user_params: Sample user parameters fixture.
        """
        response = client.post(
            '/api/mirror-config',
            data=json.dumps(sample_user_params),
            content_type='application/json'
        )
        data = json.loads(response.data)
        assert 'timestamp' in data
    
    def test_mirror_config_with_empty_body(self, client):
        """Test mirror config handles empty request body.

        Args:
            client: Flask test client fixture.
        """
        response = client.post(
            '/api/mirror-config',
            data=json.dumps({}),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'sessionId' in data
        assert 'config' in data
    
    def test_mirror_config_with_no_content_type(self, client):
        """Test mirror config handles request without content type.

        Args:
            client: Flask test client fixture.
        """
        response = client.post('/api/mirror-config')
        # Flask returns 415 for POST without proper content type when using get_json()
        assert response.status_code in [200, 415]
    
    def test_mirror_config_session_reuse(self, client, sample_user_params):
        """Test that providing existing session ID reuses the session.

        Args:
            client: Flask test client fixture.
            sample_user_params: Sample user parameters fixture.
        """
        # First request to get a session ID
        response1 = client.post(
            '/api/mirror-config',
            data=json.dumps(sample_user_params),
            content_type='application/json'
        )
        data1 = json.loads(response1.data)
        session_id = data1['sessionId']
        
        # Second request with the same session ID
        sample_user_params['sessionId'] = session_id
        response2 = client.post(
            '/api/mirror-config',
            data=json.dumps(sample_user_params),
            content_type='application/json'
        )
        data2 = json.loads(response2.data)
        
        assert data2['sessionId'] == session_id
    
    def test_mirror_config_mobile_detection(self, client, mobile_user_params):
        """Test that mobile screen size is detected.

        Args:
            client: Flask test client fixture.
            mobile_user_params: Mobile user parameters fixture.
        """
        response = client.post(
            '/api/mirror-config',
            data=json.dumps(mobile_user_params),
            content_type='application/json'
        )
        data = json.loads(response.data)
        assert data['config']['metadata']['isMobile'] is True
    
    def test_mirror_config_tablet_detection(self, client):
        """Test that tablet screen size is detected.

        Args:
            client: Flask test client fixture.
        """
        params = {
            'screenWidth': 800,
            'screenHeight': 1024,
            'timezone': 'UTC',
            'userAgent': 'TestTablet/1.0'
        }
        response = client.post(
            '/api/mirror-config',
            data=json.dumps(params),
            content_type='application/json'
        )
        data = json.loads(response.data)
        assert data['config']['metadata']['isTablet'] is True
    
    def test_mirror_config_large_screen_detection(self, client):
        """Test that large screen size is detected.

        Args:
            client: Flask test client fixture.
        """
        params = {
            'screenWidth': 2560,
            'screenHeight': 1440,
            'timezone': 'UTC',
            'userAgent': 'TestBrowser/1.0'
        }
        response = client.post(
            '/api/mirror-config',
            data=json.dumps(params),
            content_type='application/json'
        )
        data = json.loads(response.data)
        assert data['config']['metadata']['isLargeScreen'] is True


class TestSessionEndpoint:
    """Tests for the /api/session/<session_id> endpoint."""
    
    def test_get_existing_session(self, client, sample_user_params):
        """Test retrieving an existing session.

        Args:
            client: Flask test client fixture.
            sample_user_params: Sample user parameters fixture.
        """
        # First create a session
        response1 = client.post(
            '/api/mirror-config',
            data=json.dumps(sample_user_params),
            content_type='application/json'
        )
        data1 = json.loads(response1.data)
        session_id = data1['sessionId']
        
        # Then retrieve it
        response2 = client.get(f'/api/session/{session_id}')
        data2 = json.loads(response2.data)
        
        assert response2.status_code == 200
        assert data2['found'] is True
        assert data2['sessionId'] == session_id
    
    def test_get_nonexistent_session(self, client):
        """Test retrieving a non-existent session returns 404.

        Args:
            client: Flask test client fixture.
        """
        response = client.get('/api/session/nonexistent1234')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['found'] is False


class TestStaticFiles:
    """Tests for static file serving."""
    
    def test_serve_index_html(self, client):
        """Test that index.html is served at root.

        Args:
            client: Flask test client fixture.
        """
        response = client.get('/')
        assert response.status_code == 200
        assert b'The Mirror Web' in response.data
    
    def test_serve_css_file(self, client):
        """Test that CSS file is served.

        Args:
            client: Flask test client fixture.
        """
        response = client.get('/style.css')
        assert response.status_code == 200
        assert b':root' in response.data
    
    def test_serve_js_file(self, client):
        """Test that JavaScript file is served.

        Args:
            client: Flask test client fixture.
        """
        response = client.get('/main.js')
        assert response.status_code == 200
        assert b'MirrorWeb' in response.data
