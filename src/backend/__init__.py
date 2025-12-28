"""
Backend package for The Mirror Web.
"""

from .server import create_app, generate_mirror_config, generate_session_id

__all__ = ['create_app', 'generate_mirror_config', 'generate_session_id']
