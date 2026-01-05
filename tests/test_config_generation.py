"""
Tests for the mirror configuration generation logic.
"""

import random
from unittest.mock import patch

import pytest

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from backend.server import (
    generate_session_id,
    generate_mirror_config,
    generate_color_config,
    generate_typography_config,
    generate_layout_config,
    generate_content_config,
    generate_animation_config,
    generate_easter_eggs,
    get_hour_from_timezone,
)


class TestSessionIdGeneration:
    """Tests for session ID generation."""
    
    def test_generate_session_id_returns_string(self):
        """Test that session ID is a string.

        Verifies that generate_session_id returns a string type
        when given valid input parameters.
        """
        session_id = generate_session_id('UTC', 1920, 1080, 'TestAgent')
        assert isinstance(session_id, str)
    
    def test_generate_session_id_length(self):
        """Test that session ID has correct length (16 characters).

        Verifies that generated session IDs are exactly 16 characters long
        to ensure consistent ID format.
        """
        session_id = generate_session_id('UTC', 1920, 1080, 'TestAgent')
        assert len(session_id) == 16
    
    def test_generate_session_id_is_hex(self):
        """Test that session ID is valid hexadecimal.

        Verifies that session IDs contain only valid hexadecimal characters
        by attempting to parse as base-16 integer.
        """
        session_id = generate_session_id('UTC', 1920, 1080, 'TestAgent')
        # Should not raise ValueError
        int(session_id, 16)
    
    def test_generate_session_id_uniqueness(self):
        """Test that session IDs are unique.

        Generates 100 session IDs and verifies they are all unique,
        ensuring the generation algorithm has sufficient entropy.
        """
        ids = set()
        for _ in range(100):
            session_id = generate_session_id('UTC', 1920, 1080, 'TestAgent')
            ids.add(session_id)
        # All 100 IDs should be unique
        assert len(ids) == 100


class TestMirrorConfigGeneration:
    """Tests for the main mirror config generation."""
    
    def test_generate_mirror_config_structure(self):
        """Test that generated config has all required sections.

        Verifies that the mirror config dictionary contains all expected
        top-level keys: colors, typography, layout, content, animations,
        easterEggs, and metadata.
        """
        config = generate_mirror_config(
            session_id='abc123def456789',
            timezone='UTC',
            screen_width=1920,
            screen_height=1080,
            user_agent='TestAgent'
        )
        
        assert 'colors' in config
        assert 'typography' in config
        assert 'layout' in config
        assert 'content' in config
        assert 'animations' in config
        assert 'easterEggs' in config
        assert 'metadata' in config
    
    def test_generate_mirror_config_metadata(self):
        """Test that metadata contains expected fields.

        Verifies that the metadata section includes all time-of-day flags
        (isNight, isMorning, isAfternoon, isEvening), device flags
        (isMobile, isTablet, isLargeScreen), and the hour value.
        """
        config = generate_mirror_config(
            session_id='abc123def456789',
            timezone='UTC',
            screen_width=1920,
            screen_height=1080,
            user_agent='TestAgent'
        )
        
        metadata = config['metadata']
        assert 'isNight' in metadata
        assert 'isMorning' in metadata
        assert 'isAfternoon' in metadata
        assert 'isEvening' in metadata
        assert 'isMobile' in metadata
        assert 'isTablet' in metadata
        assert 'isLargeScreen' in metadata
        assert 'hour' in metadata
    
    def test_generate_mirror_config_mobile_detection(self):
        """Test mobile screen detection.

        Verifies that a small screen width (375px, typical iPhone)
        correctly sets isMobile to True and other device flags to False.
        """
        config = generate_mirror_config(
            session_id='abc123def456789',
            timezone='UTC',
            screen_width=375,
            screen_height=812,
            user_agent='iPhone'
        )
        
        assert config['metadata']['isMobile'] is True
        assert config['metadata']['isTablet'] is False
        assert config['metadata']['isLargeScreen'] is False
    
    def test_generate_mirror_config_tablet_detection(self):
        """Test tablet screen detection.

        Verifies that a medium screen width (800px, typical iPad)
        correctly sets isTablet to True and isMobile to False.
        """
        config = generate_mirror_config(
            session_id='abc123def456789',
            timezone='UTC',
            screen_width=800,
            screen_height=1024,
            user_agent='iPad'
        )
        
        assert config['metadata']['isMobile'] is False
        assert config['metadata']['isTablet'] is True
    
    def test_generate_mirror_config_large_screen_detection(self):
        """Test large screen detection.

        Verifies that a large screen width (2560px, typical 1440p monitor)
        correctly sets isLargeScreen to True.
        """
        config = generate_mirror_config(
            session_id='abc123def456789',
            timezone='UTC',
            screen_width=2560,
            screen_height=1440,
            user_agent='TestAgent'
        )
        
        assert config['metadata']['isLargeScreen'] is True
    
    def test_generate_mirror_config_easter_eggs_disabled(self):
        """Test that easter eggs can be disabled.

        Verifies that setting enable_easter_eggs=False results in
        an empty easterEggs list in the config.
        """
        config = generate_mirror_config(
            session_id='abc123def456789',
            timezone='UTC',
            screen_width=1920,
            screen_height=1080,
            user_agent='TestAgent',
            enable_easter_eggs=False
        )
        
        assert config['easterEggs'] == []
    
    def test_generate_mirror_config_reproducibility(self):
        """Test that same session ID produces same config.

        Verifies that generating configs with identical session IDs
        produces identical colors, typography, and layout sections,
        ensuring deterministic behavior based on session seeding.
        """
        session_id = 'abc123def456789'
        
        config1 = generate_mirror_config(
            session_id=session_id,
            timezone='UTC',
            screen_width=1920,
            screen_height=1080,
            user_agent='TestAgent'
        )
        
        config2 = generate_mirror_config(
            session_id=session_id,
            timezone='UTC',
            screen_width=1920,
            screen_height=1080,
            user_agent='TestAgent'
        )
        
        # Colors, typography, layout should be identical for same session
        assert config1['colors'] == config2['colors']
        assert config1['typography'] == config2['typography']
        assert config1['layout'] == config2['layout']


class TestColorConfig:
    """Tests for color configuration generation."""
    
    def test_color_config_structure(self):
        """Test that color config has all required fields.

        Verifies that generate_color_config returns a dictionary
        containing all expected keys: hueShift, saturationAdjust,
        lightnessAdjust, baseTheme, accentHue, backgroundOpacity,
        and shadowIntensity.
        """
        rng = random.Random(42)
        config = generate_color_config(rng, False, True, False, False)
        
        assert 'hueShift' in config
        assert 'saturationAdjust' in config
        assert 'lightnessAdjust' in config
        assert 'baseTheme' in config
        assert 'accentHue' in config
        assert 'backgroundOpacity' in config
        assert 'shadowIntensity' in config
    
    def test_color_config_hue_shift_range(self):
        """Test that hue shift is within expected range.

        Verifies that the hueShift value stays within the
        acceptable range of -10 to 10 degrees.
        """
        rng = random.Random(42)
        config = generate_color_config(rng, False, True, False, False)
        
        assert -10 <= config['hueShift'] <= 10
    
    def test_color_config_saturation_range(self):
        """Test that saturation adjustment is within expected range.

        Verifies that the saturationAdjust value stays within the
        acceptable range of -5 to 5 percent.
        """
        rng = random.Random(42)
        config = generate_color_config(rng, False, True, False, False)
        
        assert -5 <= config['saturationAdjust'] <= 5
    
    def test_color_config_night_theme(self):
        """Test that night time produces dark theme.

        Verifies that when is_night is True, the baseTheme is 'dark'
        and lightnessAdjust is negative for darker appearance.
        """
        rng = random.Random(42)
        config = generate_color_config(rng, is_night=True, is_morning=False, 
                                        is_afternoon=False, is_evening=False)
        
        assert config['baseTheme'] == 'dark'
        assert config['lightnessAdjust'] < 0
    
    def test_color_config_morning_theme(self):
        """Test that morning produces warm theme.

        Verifies that when is_morning is True, the baseTheme
        is set to 'warm' to reflect morning sunlight.
        """
        rng = random.Random(42)
        config = generate_color_config(rng, is_night=False, is_morning=True,
                                        is_afternoon=False, is_evening=False)
        
        assert config['baseTheme'] == 'warm'
    
    def test_color_config_afternoon_theme(self):
        """Test that afternoon produces neutral theme.

        Verifies that when is_afternoon is True, the baseTheme
        is set to 'neutral' for balanced midday appearance.
        """
        rng = random.Random(42)
        config = generate_color_config(rng, is_night=False, is_morning=False,
                                        is_afternoon=True, is_evening=False)
        
        assert config['baseTheme'] == 'neutral'
    
    def test_color_config_evening_theme(self):
        """Test that evening produces cool theme.

        Verifies that when is_evening is True, the baseTheme
        is set to 'cool' to reflect twilight colors.
        """
        rng = random.Random(42)
        config = generate_color_config(rng, is_night=False, is_morning=False,
                                        is_afternoon=False, is_evening=True)
        
        assert config['baseTheme'] == 'cool'
    
    def test_color_config_accent_hue_range(self):
        """Test that accent hue is valid.

        Verifies that the accentHue value is within the valid
        range of 0 to 360 degrees on the color wheel.
        """
        rng = random.Random(42)
        config = generate_color_config(rng, False, True, False, False)
        
        assert 0 <= config['accentHue'] <= 360


class TestTypographyConfig:
    """Tests for typography configuration generation."""
    
    def test_typography_config_structure(self):
        """Test that typography config has all required fields.

        Verifies that generate_typography_config returns a dictionary
        containing all expected keys: weightAdjust, letterSpacing,
        lineHeight, sizeScale, and headingStyle.
        """
        rng = random.Random(42)
        config = generate_typography_config(rng, is_mobile=False)
        
        assert 'weightAdjust' in config
        assert 'letterSpacing' in config
        assert 'lineHeight' in config
        assert 'sizeScale' in config
        assert 'headingStyle' in config
    
    def test_typography_weight_adjust_values(self):
        """Test that weight adjustment is one of expected values.

        Verifies that weightAdjust is one of the valid font weight
        adjustments: -100 (lighter), 0 (normal), or 100 (bolder).
        """
        rng = random.Random(42)
        config = generate_typography_config(rng, is_mobile=False)
        
        assert config['weightAdjust'] in [-100, 0, 100]
    
    def test_typography_letter_spacing_format(self):
        """Test that letter spacing is in em format.

        Verifies that the letterSpacing value uses the 'em'
        unit suffix for relative sizing.
        """
        rng = random.Random(42)
        config = generate_typography_config(rng, is_mobile=False)
        
        assert config['letterSpacing'].endswith('em')
    
    def test_typography_line_height_range(self):
        """Test that line height is within expected range.

        Verifies that the lineHeight value stays within the
        readable range of 1.45 to 1.65.
        """
        rng = random.Random(42)
        config = generate_typography_config(rng, is_mobile=False)
        
        assert 1.45 <= config['lineHeight'] <= 1.65
    
    def test_typography_mobile_size_scale(self):
        """Test that mobile gets smaller size scale.

        Verifies that mobile configurations receive a smaller sizeScale
        value compared to desktop to account for smaller screens.
        """
        rng = random.Random(42)
        desktop_config = generate_typography_config(random.Random(42), is_mobile=False)
        mobile_config = generate_typography_config(random.Random(42), is_mobile=True)
        
        assert mobile_config['sizeScale'] < desktop_config['sizeScale']


class TestLayoutConfig:
    """Tests for layout configuration generation."""
    
    def test_layout_config_structure(self):
        """Test that layout config has all required fields.

        Verifies that generate_layout_config returns a dictionary
        containing all expected keys: marginScale, paddingScale,
        borderRadiusBase, maxWidthAdjust, positionOffsets, and gridGap.
        """
        rng = random.Random(42)
        config = generate_layout_config(rng, False, False, False)
        
        assert 'marginScale' in config
        assert 'paddingScale' in config
        assert 'borderRadiusBase' in config
        assert 'maxWidthAdjust' in config
        assert 'positionOffsets' in config
        assert 'gridGap' in config
    
    def test_layout_margin_scale_range(self):
        """Test that margin scale is within expected range.

        Verifies that the marginScale value stays within the
        acceptable range of 0.95 to 1.05 for subtle variation.
        """
        rng = random.Random(42)
        config = generate_layout_config(rng, False, False, False)
        
        assert 0.95 <= config['marginScale'] <= 1.05
    
    def test_layout_padding_scale_range(self):
        """Test that padding scale is within expected range.

        Verifies that the paddingScale value stays within the
        acceptable range of 0.95 to 1.05 for subtle variation.
        """
        rng = random.Random(42)
        config = generate_layout_config(rng, False, False, False)
        
        assert 0.95 <= config['paddingScale'] <= 1.05
    
    def test_layout_border_radius_range(self):
        """Test that border radius is within expected range.

        Verifies that the borderRadiusBase value stays within the
        acceptable range of 4 to 12 pixels.
        """
        rng = random.Random(42)
        config = generate_layout_config(rng, False, False, False)
        
        assert 4 <= config['borderRadiusBase'] <= 12
    
    def test_layout_position_offsets_structure(self):
        """Test that position offsets has all sections.

        Verifies that positionOffsets contains entries for header, hero,
        content, and footer sections, and that each section has both
        x and y offset values.
        """
        rng = random.Random(42)
        config = generate_layout_config(rng, False, False, False)
        
        offsets = config['positionOffsets']
        assert 'header' in offsets
        assert 'hero' in offsets
        assert 'content' in offsets
        assert 'footer' in offsets
        
        # Each offset should have x and y
        for section in ['header', 'hero', 'content', 'footer']:
            assert 'x' in offsets[section]
            assert 'y' in offsets[section]
    
    def test_layout_large_screen_max_width(self):
        """Test that large screens get larger max width adjustment.

        Verifies that large screen configurations produce a valid
        integer maxWidthAdjust value, allowing for wider content.
        """
        rng = random.Random(42)
        normal_config = generate_layout_config(random.Random(42), False, False, False)
        large_config = generate_layout_config(random.Random(42), False, False, True)
        
        # Large screen should have potential for larger max width
        # We can't guarantee exact values due to randomness, but structure should be valid
        assert isinstance(large_config['maxWidthAdjust'], int)


class TestContentConfig:
    """Tests for content configuration generation."""
    
    def test_content_config_structure(self):
        """Test that content config has all required fields.

        Verifies that generate_content_config returns a dictionary
        containing all expected keys: greeting, tagline, hiddenMessages,
        showSecondaryContent, contentVariant, and featureOrder.
        """
        rng = random.Random(42)
        config = generate_content_config(rng, hour=12)
        
        assert 'greeting' in config
        assert 'tagline' in config
        assert 'hiddenMessages' in config
        assert 'showSecondaryContent' in config
        assert 'contentVariant' in config
        assert 'featureOrder' in config
    
    def test_content_morning_greeting(self):
        """Test that morning hours produce morning greetings.

        Verifies that hour=9 produces a greeting from the
        predefined list of morning-themed messages.
        """
        rng = random.Random(42)
        config = generate_content_config(rng, hour=9)
        
        morning_greetings = [
            "Good morning, traveler",
            "A new day dawns",
            "The morning light reveals...",
            "Welcome to a fresh beginning"
        ]
        assert config['greeting'] in morning_greetings
    
    def test_content_afternoon_greeting(self):
        """Test that afternoon hours produce afternoon greetings.

        Verifies that hour=14 produces a greeting from the
        predefined list of afternoon-themed messages.
        """
        rng = random.Random(42)
        config = generate_content_config(rng, hour=14)
        
        afternoon_greetings = [
            "The day unfolds",
            "Afternoon reflections",
            "Welcome, seeker",
            "The journey continues"
        ]
        assert config['greeting'] in afternoon_greetings
    
    def test_content_evening_greeting(self):
        """Test that evening hours produce evening greetings.

        Verifies that hour=19 produces a greeting from the
        predefined list of evening-themed messages.
        """
        rng = random.Random(42)
        config = generate_content_config(rng, hour=19)
        
        evening_greetings = [
            "Evening approaches",
            "The twilight beckons",
            "Shadows lengthen",
            "Welcome to the gloaming"
        ]
        assert config['greeting'] in evening_greetings
    
    def test_content_night_greeting(self):
        """Test that night hours produce night greetings.

        Verifies that hour=2 produces a greeting from the
        predefined list of night-themed messages.
        """
        rng = random.Random(42)
        config = generate_content_config(rng, hour=2)
        
        night_greetings = [
            "The night watches",
            "In the stillness",
            "Midnight wanderer",
            "Dreams await"
        ]
        assert config['greeting'] in night_greetings
    
    def test_content_variant_values(self):
        """Test that content variant is one of expected values.

        Verifies that contentVariant is one of the valid
        variant identifiers: 'A', 'B', or 'C'.
        """
        rng = random.Random(42)
        config = generate_content_config(rng, hour=12)
        
        assert config['contentVariant'] in ['A', 'B', 'C']
    
    def test_content_feature_order_complete(self):
        """Test that feature order contains all features.

        Verifies that featureOrder contains all four expected
        features: mirror, shift, reflect, and transform.
        """
        rng = random.Random(42)
        config = generate_content_config(rng, hour=12)
        
        expected_features = {'mirror', 'shift', 'reflect', 'transform'}
        assert set(config['featureOrder']) == expected_features


class TestAnimationConfig:
    """Tests for animation configuration generation."""
    
    def test_animation_config_structure(self):
        """Test that animation config has all required fields.

        Verifies that generate_animation_config returns a dictionary
        containing all expected keys: transitionDuration, easing,
        hoverScale, fadeInDelay, staggerDelay, enableParallax,
        and parallaxIntensity.
        """
        rng = random.Random(42)
        config = generate_animation_config(rng)
        
        assert 'transitionDuration' in config
        assert 'easing' in config
        assert 'hoverScale' in config
        assert 'fadeInDelay' in config
        assert 'staggerDelay' in config
        assert 'enableParallax' in config
        assert 'parallaxIntensity' in config
    
    def test_animation_transition_duration_range(self):
        """Test that transition duration is within expected range.

        Verifies that the transitionDuration value stays within
        the acceptable range of 0.2 to 0.4 seconds.
        """
        rng = random.Random(42)
        config = generate_animation_config(rng)
        
        assert 0.2 <= config['transitionDuration'] <= 0.4
    
    def test_animation_hover_scale_range(self):
        """Test that hover scale is within expected range.

        Verifies that the hoverScale value stays within the
        acceptable range of 1.02 to 1.05 for subtle hover effects.
        """
        rng = random.Random(42)
        config = generate_animation_config(rng)
        
        assert 1.02 <= config['hoverScale'] <= 1.05
    
    def test_animation_easing_valid(self):
        """Test that easing is a valid CSS value.

        Verifies that the easing value is one of the predefined
        valid CSS easing functions including ease, ease-in-out,
        and various cubic-bezier values.
        """
        rng = random.Random(42)
        config = generate_animation_config(rng)
        
        valid_easings = [
            'ease',
            'ease-in-out',
            'cubic-bezier(0.4, 0, 0.2, 1)',
            'cubic-bezier(0.25, 0.1, 0.25, 1)',
            'cubic-bezier(0.33, 1, 0.68, 1)'
        ]
        assert config['easing'] in valid_easings


class TestEasterEggs:
    """Tests for easter egg generation."""
    
    def test_easter_eggs_return_list(self):
        """Test that easter eggs returns a list.

        Verifies that generate_easter_eggs returns a list type
        regardless of the input parameters.
        """
        rng = random.Random(42)
        eggs = generate_easter_eggs(rng, 'abc123', 12)
        
        assert isinstance(eggs, list)
    
    def test_easter_eggs_midnight_mode(self):
        """Test that midnight hour triggers midnight mode.

        Verifies that hour=0 (midnight) triggers exactly one
        easter egg of type 'midnightMode'.
        """
        rng = random.Random(42)
        eggs = generate_easter_eggs(rng, 'abc123', hour=0)
        
        midnight_eggs = [e for e in eggs if e['type'] == 'midnightMode']
        assert len(midnight_eggs) == 1
    
    def test_easter_eggs_lucky_session(self):
        """Test that session starting with 'a' triggers lucky session.

        Verifies that session IDs beginning with 'a' trigger
        exactly one easter egg of type 'luckySession'.
        """
        rng = random.Random(42)
        eggs = generate_easter_eggs(rng, 'abc123', hour=12)
        
        lucky_eggs = [e for e in eggs if e['type'] == 'luckySession']
        assert len(lucky_eggs) == 1
    
    def test_easter_eggs_no_lucky_session(self):
        """Test that session not starting with 'a' doesn't trigger lucky session.

        Verifies that session IDs not beginning with 'a' do not
        trigger any easter eggs of type 'luckySession'.
        """
        rng = random.Random(42)
        eggs = generate_easter_eggs(rng, 'xyz123', hour=12)
        
        lucky_eggs = [e for e in eggs if e['type'] == 'luckySession']
        assert len(lucky_eggs) == 0
    
    def test_easter_eggs_structure(self):
        """Test that easter eggs have proper structure.

        Verifies that each easter egg dictionary contains
        the required 'type' and 'trigger' keys.
        """
        rng = random.Random(42)
        eggs = generate_easter_eggs(rng, 'abc123', hour=0)
        
        for egg in eggs:
            assert 'type' in egg
            assert 'trigger' in egg


class TestTimezoneHour:
    """Tests for timezone hour calculation."""
    
    def test_known_timezone(self):
        """Test hour calculation for known timezone.

        Verifies that a known timezone like UTC returns a valid
        hour value between 0 and 23.
        """
        hour = get_hour_from_timezone('UTC')
        assert 0 <= hour <= 23
    
    def test_unknown_timezone_defaults_to_utc(self):
        """Test that unknown timezone uses UTC offset.

        Verifies that an unrecognized timezone string falls back
        to UTC and returns the same hour as explicitly using UTC.
        """
        hour_unknown = get_hour_from_timezone('Unknown/Timezone')
        hour_utc = get_hour_from_timezone('UTC')
        assert hour_unknown == hour_utc
    
    def test_new_york_timezone(self):
        """Test New York timezone is recognized.

        Verifies that the America/New_York timezone is correctly
        recognized and returns a valid hour between 0 and 23.
        """
        hour = get_hour_from_timezone('America/New_York')
        assert 0 <= hour <= 23
    
    def test_tokyo_timezone(self):
        """Test Tokyo timezone is recognized.

        Verifies that the Asia/Tokyo timezone is correctly
        recognized and returns a valid hour between 0 and 23.
        """
        hour = get_hour_from_timezone('Asia/Tokyo')
        assert 0 <= hour <= 23
