"""
The Mirror Web - Backend Server

A Flask-based backend that generates unique "mirror configurations" for each user session,
creating subtle variations in the frontend experience based on user parameters.
"""

import hashlib
import json
import os
import random
import time
from datetime import datetime
from typing import Any, Optional

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS


def create_app(config: Optional[dict] = None) -> Flask:
    """Create and configure the Flask application.

    Args:
        config: Optional dictionary of configuration overrides to apply
            to the Flask app configuration.

    Returns:
        A configured Flask application instance with all routes registered.
    """
    app = Flask(__name__, static_folder='../frontend', static_url_path='')
    
    # Default configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
    app.config['ENABLE_EASTER_EGGS'] = os.getenv('ENABLE_EASTER_EGGS', 'true').lower() == 'true'
    app.config['ENABLE_SESSION_STORAGE'] = os.getenv('ENABLE_SESSION_STORAGE', 'false').lower() == 'true'
    
    # Override with provided config
    if config:
        app.config.update(config)
    
    CORS(app)
    
    # In-memory session storage (for demo purposes)
    session_storage: dict[str, dict] = {}
    
    @app.route('/')
    def serve_index():
        """Serve the main index.html file."""
        return send_from_directory(app.static_folder, 'index.html')
    
    @app.route('/<path:path>')
    def serve_static(path: str):
        """Serve static files from the frontend directory."""
        return send_from_directory(app.static_folder, path)
    
    @app.route('/api/mirror-config', methods=['POST'])
    def get_mirror_config():
        """
        Generate a mirror configuration based on user parameters.
        
        Expected request body:
        {
            "timezone": "America/New_York",
            "screenWidth": 1920,
            "screenHeight": 1080,
            "userAgent": "...",
            "sessionId": "optional-existing-session-id"
        }
        
        Returns a configuration object with styling and content variations.
        """
        data = request.get_json() or {}
        
        # Extract user parameters
        timezone = data.get('timezone', 'UTC')
        screen_width = data.get('screenWidth', 1920)
        screen_height = data.get('screenHeight', 1080)
        user_agent = data.get('userAgent', '')
        existing_session_id = data.get('sessionId')
        
        # Generate or retrieve session ID
        if existing_session_id and existing_session_id in session_storage:
            session_id = existing_session_id
            config = session_storage[session_id]
        else:
            session_id = generate_session_id(timezone, screen_width, screen_height, user_agent)
            config = generate_mirror_config(
                session_id=session_id,
                timezone=timezone,
                screen_width=screen_width,
                screen_height=screen_height,
                user_agent=user_agent,
                enable_easter_eggs=app.config['ENABLE_EASTER_EGGS']
            )
            
            # Store session if enabled
            if app.config['ENABLE_SESSION_STORAGE']:
                session_storage[session_id] = config
        
        return jsonify({
            'sessionId': session_id,
            'config': config,
            'timestamp': datetime.utcnow().isoformat()
        })
    
    @app.route('/api/health', methods=['GET'])
    def health_check():
        """Health check endpoint for monitoring."""
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'version': '1.0.0'
        })
    
    @app.route('/api/session/<session_id>', methods=['GET'])
    def get_session(session_id: str):
        """Retrieve an existing session configuration."""
        if session_id in session_storage:
            return jsonify({
                'sessionId': session_id,
                'config': session_storage[session_id],
                'found': True
            })
        return jsonify({
            'sessionId': session_id,
            'config': None,
            'found': False
        }), 404
    
    return app


def generate_session_id(
    timezone: str,
    screen_width: int,
    screen_height: int,
    user_agent: str
) -> str:
    """Generate a unique session ID based on user parameters and timestamp.

    Creates a SHA-256 hash from user parameters combined with current time
    and a random value to ensure uniqueness.

    Args:
        timezone: The user's timezone string (e.g., 'America/New_York').
        screen_width: The user's screen width in pixels.
        screen_height: The user's screen height in pixels.
        user_agent: The user's browser user agent string.

    Returns:
        A 16-character hexadecimal session ID.
    """
    unique_string = f"{timezone}:{screen_width}x{screen_height}:{user_agent}:{time.time()}:{random.random()}"
    return hashlib.sha256(unique_string.encode()).hexdigest()[:16]


def generate_mirror_config(
    session_id: str,
    timezone: str,
    screen_width: int,
    screen_height: int,
    user_agent: str,
    enable_easter_eggs: bool = True
) -> dict[str, Any]:
    """Generate a complete mirror configuration based on user parameters.

    This creates subtle variations in:
    - Color scheme (hue shifts, saturation adjustments)
    - Typography (font weights, letter spacing)
    - Layout (margins, padding, element positions)
    - Content (text variations, visibility of elements)
    - Animations (timing, easing functions)

    Args:
        session_id: The unique session identifier used as a seed for
            reproducible randomness.
        timezone: The user's timezone string (e.g., 'America/New_York').
        screen_width: The user's screen width in pixels.
        screen_height: The user's screen height in pixels.
        user_agent: The user's browser user agent string.
        enable_easter_eggs: Whether to include easter egg configurations.
            Defaults to True.

    Returns:
        A dictionary containing all configuration sections: colors, typography,
        layout, content, animations, easterEggs, and metadata.
    """
    # Use session_id as seed for reproducible randomness
    seed = int(session_id, 16) % (2**32)
    rng = random.Random(seed)
    
    # Time-based adjustments
    hour = get_hour_from_timezone(timezone)
    is_night = hour < 6 or hour >= 20
    is_morning = 6 <= hour < 12
    is_afternoon = 12 <= hour < 17
    is_evening = 17 <= hour < 20
    
    # Screen-based adjustments
    is_mobile = screen_width < 768
    is_tablet = 768 <= screen_width < 1024
    is_large_screen = screen_width >= 1920
    
    # Generate color variations
    colors = generate_color_config(rng, is_night, is_morning, is_afternoon, is_evening)
    
    # Generate typography variations
    typography = generate_typography_config(rng, is_mobile)
    
    # Generate layout variations
    layout = generate_layout_config(rng, is_mobile, is_tablet, is_large_screen)
    
    # Generate content variations
    content = generate_content_config(rng, hour)
    
    # Generate animation variations
    animations = generate_animation_config(rng)
    
    # Generate easter eggs (if enabled)
    easter_eggs = []
    if enable_easter_eggs:
        easter_eggs = generate_easter_eggs(rng, session_id, hour)
    
    return {
        'colors': colors,
        'typography': typography,
        'layout': layout,
        'content': content,
        'animations': animations,
        'easterEggs': easter_eggs,
        'metadata': {
            'isNight': is_night,
            'isMorning': is_morning,
            'isAfternoon': is_afternoon,
            'isEvening': is_evening,
            'isMobile': is_mobile,
            'isTablet': is_tablet,
            'isLargeScreen': is_large_screen,
            'hour': hour
        }
    }


def get_hour_from_timezone(timezone: str) -> int:
    """Get the current hour for a given timezone.

    Simplified implementation that uses a predefined mapping of timezone
    offsets rather than a full timezone library.

    Args:
        timezone: A timezone string (e.g., 'America/New_York', 'Europe/London').
            If not found in the mapping, defaults to UTC.

    Returns:
        The current hour (0-23) in the specified timezone.
    """
    try:
        # Simple timezone offset mapping
        timezone_offsets = {
            'America/New_York': -5,
            'America/Los_Angeles': -8,
            'America/Chicago': -6,
            'America/Denver': -7,
            'Europe/London': 0,
            'Europe/Paris': 1,
            'Europe/Berlin': 1,
            'Asia/Tokyo': 9,
            'Asia/Shanghai': 8,
            'Asia/Dubai': 4,
            'Australia/Sydney': 11,
            'Pacific/Auckland': 13,
            'UTC': 0
        }
        
        offset = timezone_offsets.get(timezone, 0)
        utc_hour = datetime.utcnow().hour
        local_hour = (utc_hour + offset) % 24
        return local_hour
    except Exception:
        return datetime.utcnow().hour


def generate_color_config(
    rng: random.Random,
    is_night: bool,
    is_morning: bool,
    is_afternoon: bool,
    is_evening: bool
) -> dict[str, Any]:
    """Generate subtle color variations based on time of day.

    Args:
        rng: A seeded Random instance for reproducible randomness.
        is_night: True if current time is night (before 6am or after 8pm).
        is_morning: True if current time is morning (6am-12pm).
        is_afternoon: True if current time is afternoon (12pm-5pm).
        is_evening: True if current time is evening (5pm-8pm).

    Returns:
        A dictionary containing color configuration values including hueShift,
        saturationAdjust, lightnessAdjust, baseTheme, accentHue,
        backgroundOpacity, and shadowIntensity.
    """
    # Base hue shift (-10 to +10 degrees)
    hue_shift = rng.uniform(-10, 10)
    
    # Saturation adjustment (-5% to +5%)
    saturation_adjust = rng.uniform(-5, 5)
    
    # Lightness adjustment based on time of day
    if is_night:
        lightness_adjust = rng.uniform(-10, -5)
        base_theme = 'dark'
    elif is_morning:
        lightness_adjust = rng.uniform(0, 5)
        base_theme = 'warm'
    elif is_afternoon:
        lightness_adjust = rng.uniform(-2, 2)
        base_theme = 'neutral'
    elif is_evening:
        lightness_adjust = rng.uniform(-5, 0)
        base_theme = 'cool'
    else:
        lightness_adjust = 0
        base_theme = 'neutral'
    
    # Accent color variation
    accent_hue = rng.randint(0, 360)
    
    return {
        'hueShift': round(hue_shift, 2),
        'saturationAdjust': round(saturation_adjust, 2),
        'lightnessAdjust': round(lightness_adjust, 2),
        'baseTheme': base_theme,
        'accentHue': accent_hue,
        'backgroundOpacity': round(rng.uniform(0.95, 1.0), 3),
        'shadowIntensity': round(rng.uniform(0.8, 1.2), 2)
    }


def generate_typography_config(rng: random.Random, is_mobile: bool) -> dict[str, Any]:
    """Generate subtle typography variations.

    Args:
        rng: A seeded Random instance for reproducible randomness.
        is_mobile: True if the user is on a mobile device (width < 768px).

    Returns:
        A dictionary containing typography configuration values including
        weightAdjust, letterSpacing, lineHeight, sizeScale, and headingStyle.
    """
    # Font weight variations (slightly lighter or bolder)
    weight_adjust = rng.choice([-100, 0, 100])
    
    # Letter spacing variations (-0.02em to +0.02em)
    letter_spacing = round(rng.uniform(-0.02, 0.02), 3)
    
    # Line height variations (1.4 to 1.7)
    line_height = round(rng.uniform(1.45, 1.65), 2)
    
    # Font size scale (98% to 102%)
    size_scale = round(rng.uniform(0.98, 1.02), 3)
    
    if is_mobile:
        size_scale *= 0.95  # Slightly smaller on mobile
    
    return {
        'weightAdjust': weight_adjust,
        'letterSpacing': f"{letter_spacing}em",
        'lineHeight': line_height,
        'sizeScale': round(size_scale, 3),
        'headingStyle': rng.choice(['normal', 'small-caps', 'normal']),
    }


def generate_layout_config(
    rng: random.Random,
    is_mobile: bool,
    is_tablet: bool,
    is_large_screen: bool
) -> dict[str, Any]:
    """Generate subtle layout variations.

    Args:
        rng: A seeded Random instance for reproducible randomness.
        is_mobile: True if the user is on a mobile device (width < 768px).
        is_tablet: True if the user is on a tablet (768px <= width < 1024px).
        is_large_screen: True if the user has a large screen (width >= 1920px).

    Returns:
        A dictionary containing layout configuration values including
        marginScale, paddingScale, borderRadiusBase, maxWidthAdjust,
        positionOffsets, and gridGap.
    """
    # Margin variations (slight adjustments)
    margin_scale = round(rng.uniform(0.95, 1.05), 3)
    
    # Padding variations
    padding_scale = round(rng.uniform(0.95, 1.05), 3)
    
    # Border radius variations
    border_radius_base = rng.randint(4, 12)
    
    # Content max-width variations
    if is_large_screen:
        max_width_adjust = rng.randint(-50, 100)
    elif is_tablet:
        max_width_adjust = rng.randint(-30, 30)
    else:
        max_width_adjust = 0
    
    # Element position micro-adjustments (in pixels)
    position_offsets = {
        'header': {'x': rng.randint(-2, 2), 'y': rng.randint(-1, 1)},
        'hero': {'x': rng.randint(-3, 3), 'y': rng.randint(-2, 2)},
        'content': {'x': rng.randint(-2, 2), 'y': rng.randint(-1, 1)},
        'footer': {'x': rng.randint(-2, 2), 'y': rng.randint(-1, 1)}
    }
    
    return {
        'marginScale': margin_scale,
        'paddingScale': padding_scale,
        'borderRadiusBase': border_radius_base,
        'maxWidthAdjust': max_width_adjust,
        'positionOffsets': position_offsets,
        'gridGap': rng.randint(16, 24)
    }


def generate_content_config(rng: random.Random, hour: int) -> dict[str, Any]:
    """Generate content variations based on user parameters.

    Args:
        rng: A seeded Random instance for reproducible randomness.
        hour: The current hour (0-23) in the user's timezone.

    Returns:
        A dictionary containing content configuration values including
        greeting, tagline, hiddenMessages, showSecondaryContent,
        contentVariant, and featureOrder.
    """
    # Greeting based on time of day
    if 5 <= hour < 12:
        greeting = rng.choice([
            "Good morning, traveler",
            "A new day dawns",
            "The morning light reveals...",
            "Welcome to a fresh beginning"
        ])
    elif 12 <= hour < 17:
        greeting = rng.choice([
            "The day unfolds",
            "Afternoon reflections",
            "Welcome, seeker",
            "The journey continues"
        ])
    elif 17 <= hour < 21:
        greeting = rng.choice([
            "Evening approaches",
            "The twilight beckons",
            "Shadows lengthen",
            "Welcome to the gloaming"
        ])
    else:
        greeting = rng.choice([
            "The night watches",
            "In the stillness",
            "Midnight wanderer",
            "Dreams await"
        ])
    
    # Taglines that appear randomly
    taglines = [
        "Every visit is unique",
        "Your reality, subtly shifted",
        "No two mirrors are alike",
        "Perception is personal",
        "The web reflects you"
    ]
    
    # Hidden messages that may or may not appear
    hidden_messages = [
        {"text": "Look closer", "probability": 0.1},
        {"text": "The pattern shifts", "probability": 0.15},
        {"text": "You've been here before", "probability": 0.05},
        {"text": "Reality is mutable", "probability": 0.1}
    ]
    
    # Determine which hidden messages appear
    visible_hidden_messages = [
        msg["text"] for msg in hidden_messages
        if rng.random() < msg["probability"]
    ]
    
    return {
        'greeting': greeting,
        'tagline': rng.choice(taglines),
        'hiddenMessages': visible_hidden_messages,
        'showSecondaryContent': rng.random() > 0.3,
        'contentVariant': rng.choice(['A', 'B', 'C']),
        'featureOrder': rng.sample(['mirror', 'shift', 'reflect', 'transform'], 4)
    }


def generate_animation_config(rng: random.Random) -> dict[str, Any]:
    """Generate animation timing and easing variations.

    Args:
        rng: A seeded Random instance for reproducible randomness.

    Returns:
        A dictionary containing animation configuration values including
        transitionDuration, easing, hoverScale, fadeInDelay, staggerDelay,
        enableParallax, and parallaxIntensity.
    """
    # Easing functions
    easings = [
        'ease',
        'ease-in-out',
        'cubic-bezier(0.4, 0, 0.2, 1)',
        'cubic-bezier(0.25, 0.1, 0.25, 1)',
        'cubic-bezier(0.33, 1, 0.68, 1)'
    ]
    
    return {
        'transitionDuration': round(rng.uniform(0.2, 0.4), 2),
        'easing': rng.choice(easings),
        'hoverScale': round(rng.uniform(1.02, 1.05), 3),
        'fadeInDelay': round(rng.uniform(0, 0.2), 2),
        'staggerDelay': round(rng.uniform(0.05, 0.15), 3),
        'enableParallax': rng.random() > 0.5,
        'parallaxIntensity': round(rng.uniform(0.02, 0.08), 3)
    }


def generate_easter_eggs(
    rng: random.Random,
    session_id: str,
    hour: int
) -> list[dict[str, Any]]:
    """Generate easter eggs that appear under specific conditions.

    Easter eggs include rare color inversions, midnight specials,
    lucky sessions, and random whispers.

    Args:
        rng: A seeded Random instance for reproducible randomness.
        session_id: The unique session identifier used to trigger
            session-based easter eggs.
        hour: The current hour (0-23) in the user's timezone.

    Returns:
        A list of easter egg dictionaries, each containing type, trigger,
        and effect-specific properties.
    """
    easter_eggs = []
    
    # Rare color inversion (1% chance)
    if rng.random() < 0.01:
        easter_eggs.append({
            'type': 'colorInversion',
            'trigger': 'immediate',
            'duration': 100,
            'message': 'A glitch in the mirror...'
        })
    
    # Midnight special (only between 00:00 and 01:00)
    if hour == 0:
        easter_eggs.append({
            'type': 'midnightMode',
            'trigger': 'immediate',
            'effect': 'starfield',
            'message': 'The witching hour'
        })
    
    # Lucky session (session ID starts with 'a')
    if session_id.startswith('a'):
        easter_eggs.append({
            'type': 'luckySession',
            'trigger': 'scroll',
            'threshold': 50,
            'message': 'You found a golden thread'
        })
    
    # Random whisper (10% chance)
    if rng.random() < 0.1:
        whispers = [
            "The walls remember",
            "Turn around",
            "It knows your name",
            "The reflection blinks"
        ]
        easter_eggs.append({
            'type': 'whisper',
            'trigger': 'idle',
            'delay': 30,
            'message': rng.choice(whispers)
        })
    
    return easter_eggs


# Application instance for running directly
app = create_app()

if __name__ == '__main__':
    from dotenv import load_dotenv
    load_dotenv()
    
    host = os.getenv('HOST', '127.0.0.1')
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', '0') == '1'
    
    app.run(host=host, port=port, debug=debug)
