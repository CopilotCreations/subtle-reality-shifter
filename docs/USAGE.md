# The Mirror Web - Usage Guide

## Table of Contents

1. [Quick Start](#quick-start)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Running the Application](#running-the-application)
5. [API Reference](#api-reference)
6. [Customization](#customization)
7. [Deployment](#deployment)
8. [Troubleshooting](#troubleshooting)

---

## Quick Start

Get up and running in 3 steps:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the server
python run.py

# 3. Open in browser
# Navigate to http://127.0.0.1:5000
```

---

## Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Git (optional, for cloning)

### Step-by-Step Installation

1. **Clone or download the repository**
   ```bash
   git clone <repository-url>
   cd subtle-reality-shifter
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Copy environment configuration**
   ```bash
   # Windows
   copy .env.example .env

   # macOS/Linux
   cp .env.example .env
   ```

5. **Edit the `.env` file** (optional)
   ```bash
   # Customize settings as needed
   FLASK_ENV=development
   FLASK_DEBUG=1
   SECRET_KEY=your-unique-secret-key
   ```

---

## Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `FLASK_ENV` | `development` | Flask environment mode |
| `FLASK_DEBUG` | `0` | Enable/disable debug mode (`1` or `0`) |
| `SECRET_KEY` | `dev-secret-key` | Secret key for session security |
| `HOST` | `127.0.0.1` | Server host address |
| `PORT` | `5000` | Server port number |
| `ENABLE_EASTER_EGGS` | `true` | Enable easter egg features |
| `ENABLE_SESSION_STORAGE` | `false` | Store sessions in memory |

### Configuration File (.env)

```ini
# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=change-this-in-production

# Server Configuration
HOST=127.0.0.1
PORT=5000

# Feature Flags
ENABLE_EASTER_EGGS=true
ENABLE_SESSION_STORAGE=false
```

---

## Running the Application

### Development Mode

```bash
# Basic run
python run.py

# With debug mode
python run.py --debug

# Custom port
python run.py --port 8080

# Custom host (accessible from network)
python run.py --host 0.0.0.0 --port 5000
```

### Command Line Options

```
usage: run.py [-h] [--host HOST] [--port PORT] [--debug]

Run The Mirror Web server

optional arguments:
  -h, --help   show this help message and exit
  --host HOST  Host to bind to (default: from .env or 127.0.0.1)
  --port PORT  Port to bind to (default: from .env or 5000)
  --debug      Enable debug mode (default: from .env or False)
```

### Production Mode

For production, use a WSGI server:

```bash
# Using Gunicorn (Linux/macOS)
pip install gunicorn
cd src && gunicorn -w 4 -b 0.0.0.0:5000 backend.server:app

# Using Waitress (Windows-compatible)
pip install waitress
cd src && waitress-serve --host=0.0.0.0 --port=5000 backend.server:app
```

---

## API Reference

### Health Check

```http
GET /api/health
```

**Response:**
```json
{
    "status": "healthy",
    "timestamp": "2024-01-15T10:30:00.000000",
    "version": "1.0.0"
}
```

### Get Mirror Configuration

```http
POST /api/mirror-config
Content-Type: application/json
```

**Request Body:**
```json
{
    "timezone": "America/New_York",
    "screenWidth": 1920,
    "screenHeight": 1080,
    "userAgent": "Mozilla/5.0...",
    "sessionId": "optional-existing-session-id"
}
```

**Response:**
```json
{
    "sessionId": "abc123def4567890",
    "timestamp": "2024-01-15T10:30:00.000000",
    "config": {
        "colors": {
            "hueShift": 3.5,
            "saturationAdjust": -2.1,
            "lightnessAdjust": 0,
            "baseTheme": "neutral",
            "accentHue": 210,
            "backgroundOpacity": 0.97,
            "shadowIntensity": 1.1
        },
        "typography": {
            "weightAdjust": 0,
            "letterSpacing": "0.01em",
            "lineHeight": 1.55,
            "sizeScale": 1.01,
            "headingStyle": "normal"
        },
        "layout": {
            "marginScale": 1.02,
            "paddingScale": 0.98,
            "borderRadiusBase": 8,
            "maxWidthAdjust": 20,
            "positionOffsets": {...},
            "gridGap": 20
        },
        "content": {
            "greeting": "The day unfolds",
            "tagline": "Your reality, subtly shifted",
            "hiddenMessages": ["Look closer"],
            "showSecondaryContent": true,
            "contentVariant": "B",
            "featureOrder": ["shift", "mirror", "transform", "reflect"]
        },
        "animations": {
            "transitionDuration": 0.28,
            "easing": "ease-in-out",
            "hoverScale": 1.03,
            "fadeInDelay": 0.1,
            "staggerDelay": 0.08,
            "enableParallax": true,
            "parallaxIntensity": 0.05
        },
        "easterEggs": [...],
        "metadata": {
            "isNight": false,
            "isMorning": false,
            "isAfternoon": true,
            "isEvening": false,
            "isMobile": false,
            "isTablet": false,
            "isLargeScreen": false,
            "hour": 14
        }
    }
}
```

### Get Existing Session

```http
GET /api/session/{sessionId}
```

**Response (found):**
```json
{
    "sessionId": "abc123def4567890",
    "config": {...},
    "found": true
}
```

**Response (not found):**
```json
{
    "sessionId": "abc123def4567890",
    "config": null,
    "found": false
}
```

---

## Customization

### Adding New Color Themes

Edit `src/frontend/style.css`:

```css
.theme-custom {
    --color-bg-primary: #yourcolor;
    --color-bg-secondary: #yourcolor;
    --color-accent: #yourcolor;
}
```

Then update `src/backend/server.py` in `generate_color_config()` to return `'custom'` as `baseTheme`.

### Adding New Greetings

Edit `src/backend/server.py` in `generate_content_config()`:

```python
if 5 <= hour < 12:
    greeting = rng.choice([
        "Good morning, traveler",
        "A new day dawns",
        "Your new greeting here",  # Add new greeting
    ])
```

### Adding New Easter Eggs

Edit `src/backend/server.py` in `generate_easter_eggs()`:

```python
# Add a new conditional easter egg
if some_condition:
    easter_eggs.append({
        'type': 'myNewEasterEgg',
        'trigger': 'scroll',  # or 'immediate', 'idle'
        'threshold': 75,      # scroll percentage
        'message': 'You found a secret!'
    })
```

Then handle it in `src/frontend/main.js` in `triggerEasterEgg()`:

```javascript
case 'myNewEasterEgg':
    // Your custom effect here
    this.showEasterEggMessage(container, egg.message);
    break;
```

### Modifying Variation Ranges

All variation ranges are defined in `src/backend/server.py`. For example, to increase hue shift range:

```python
# In generate_color_config()
hue_shift = rng.uniform(-20, 20)  # Changed from (-10, 10)
```

---

## Deployment

### Docker Deployment

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install gunicorn

COPY . .

ENV FLASK_ENV=production
ENV HOST=0.0.0.0
ENV PORT=5000

EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "src.backend.server:app"]
```

Build and run:
```bash
docker build -t mirror-web .
docker run -p 5000:5000 mirror-web
```

### Cloud Deployment

#### Render.com
1. Create a new Web Service
2. Connect your repository
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `cd src && gunicorn -w 4 -b 0.0.0.0:$PORT backend.server:app`

#### Railway.app
1. Connect repository
2. Add environment variables
3. Deploy automatically

#### Heroku
Create `Procfile`:
```
web: cd src && gunicorn -w 4 -b 0.0.0.0:$PORT backend.server:app
```

---

## Troubleshooting

### Common Issues

#### Port Already in Use
```
Error: Address already in use
```
**Solution:** Use a different port:
```bash
python run.py --port 5001
```

#### Module Not Found
```
ModuleNotFoundError: No module named 'flask'
```
**Solution:** Activate virtual environment and install dependencies:
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

#### Static Files Not Loading
**Cause:** Running from wrong directory
**Solution:** Run from project root:
```bash
cd subtle-reality-shifter
python run.py
```

#### CORS Errors in Browser
**Cause:** Frontend and backend on different origins
**Solution:** CORS is enabled by default. If issues persist, check `flask-cors` is installed.

### Debug Mode

Enable debug mode for detailed error messages:
```bash
python run.py --debug
```

Or set in `.env`:
```ini
FLASK_DEBUG=1
```

### Logging

Add logging for debugging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Getting Help

1. Check the [Architecture Documentation](ARCHITECTURE.md)
2. Review test files for expected behavior
3. Check Flask documentation: https://flask.palletsprojects.com/
4. Open an issue on the repository
