#!/usr/bin/env python3
"""
The Mirror Web - Application Entry Point

This script serves as the main entry point for running The Mirror Web application.
It loads environment variables and starts the Flask development server.

Usage:
    python run.py [--host HOST] [--port PORT] [--debug]

Examples:
    python run.py                           # Run with defaults (127.0.0.1:5000)
    python run.py --port 8080               # Run on port 8080
    python run.py --host 0.0.0.0 --debug    # Run accessible externally with debug mode
"""

import argparse
import os
import sys

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from dotenv import load_dotenv


def parse_args():
    """Parse command line arguments.

    Parses CLI arguments for host, port, and debug mode configuration.
    These arguments can override environment variable defaults.

    Returns:
        argparse.Namespace: Parsed arguments containing:
            - host (str | None): Host address to bind the server to.
            - port (int | None): Port number to bind the server to.
            - debug (bool | None): Whether to enable debug mode.
    """
    parser = argparse.ArgumentParser(
        description='Run The Mirror Web server',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
    python run.py                           # Run with defaults
    python run.py --port 8080               # Run on custom port
    python run.py --host 0.0.0.0 --debug    # Run accessible externally
        '''
    )
    
    parser.add_argument(
        '--host',
        type=str,
        default=None,
        help='Host to bind to (default: from .env or 127.0.0.1)'
    )
    
    parser.add_argument(
        '--port',
        type=int,
        default=None,
        help='Port to bind to (default: from .env or 5000)'
    )
    
    parser.add_argument(
        '--debug',
        action='store_true',
        default=None,
        help='Enable debug mode (default: from .env or False)'
    )
    
    return parser.parse_args()


def main():
    """Main entry point for the application.

    Loads environment variables, parses command line arguments,
    creates the Flask application, and starts the development server.
    CLI arguments take precedence over environment variables for
    host, port, and debug configuration.

    Raises:
        ValueError: If PORT environment variable is not a valid integer.
    """
    # Load environment variables from .env file
    load_dotenv()
    
    # Parse command line arguments
    args = parse_args()
    
    # Determine configuration (CLI args override environment variables)
    host = args.host or os.getenv('HOST', '127.0.0.1')
    port = args.port or int(os.getenv('PORT', 5000))
    debug = args.debug if args.debug is not None else os.getenv('FLASK_DEBUG', '0') == '1'
    
    # Import and create the Flask app
    from backend.server import create_app
    
    app = create_app()
    
    # Display startup information
    print(f"""
╔══════════════════════════════════════════════════════╗
║           🪞 The Mirror Web - Starting Up            ║
╠══════════════════════════════════════════════════════╣
║  Server:    http://{host}:{port:<24}      ║
║  Debug:     {'Enabled' if debug else 'Disabled':<37}  ║
║  Easter Eggs: {'Enabled' if app.config['ENABLE_EASTER_EGGS'] else 'Disabled':<34}  ║
╚══════════════════════════════════════════════════════╝
    """)
    
    # Run the Flask development server
    app.run(host=host, port=port, debug=debug)


if __name__ == '__main__':
    main()
