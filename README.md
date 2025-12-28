# 🪞 The Mirror Web

> A web experience where no two visits are exactly alike. Reality shifts subtly for each observer.

[![CI/CD Pipeline](https://github.com/YOUR_USERNAME/subtle-reality-shifter/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_USERNAME/subtle-reality-shifter/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Coverage](https://img.shields.io/badge/coverage-92%25-brightgreen.svg)](tests/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## ✨ Features

- **Dynamic Personalization**: Every visitor sees a subtly different version of the site
- **Time-Aware Theming**: Colors and content adapt to your time of day
- **Screen-Responsive Variations**: Layout adjusts based on your device
- **Easter Eggs**: Hidden features that appear under special conditions
- **Session Persistence**: Your unique mirror stays consistent throughout your visit

## 🚀 Quick Start

```bash
# Clone the repository
git clone <repository-url>
cd subtle-reality-shifter

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python run.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## 📁 Project Structure

```
subtle-reality-shifter/
├── run.py                  # Application entry point
├── requirements.txt        # Python dependencies
├── .env.example            # Environment configuration template
│
├── src/
│   ├── backend/
│   │   └── server.py       # Flask API and configuration generation
│   └── frontend/
│       ├── index.html      # Main HTML structure
│       ├── style.css       # Dynamic CSS with custom properties
│       └── main.js         # Client-side JavaScript
│
├── tests/                  # Test suite (92% coverage)
│   ├── test_api.py
│   ├── test_config_generation.py
│   └── test_app_factory.py
│
├── docs/
│   ├── ARCHITECTURE.md     # System architecture details
│   ├── USAGE.md            # Comprehensive usage guide
│   └── SUGGESTIONS.md      # Future improvement ideas
│
└── .github/workflows/
    └── ci.yml              # CI/CD pipeline
```

## 🎨 How It Works

1. **User visits the site** → Browser collects parameters (timezone, screen size)
2. **Frontend requests configuration** → POST to `/api/mirror-config`
3. **Backend generates unique config** → Uses session ID as random seed
4. **Frontend applies variations** → CSS custom properties are updated
5. **User experiences their unique mirror** → Subtle shifts in colors, typography, layout

### What Changes?

| Category | Variations |
|----------|------------|
| **Colors** | Hue shifts (±10°), saturation, lightness, accent colors |
| **Typography** | Letter spacing, line height, font weight, size scale |
| **Layout** | Margins, padding, border radius, element positions |
| **Content** | Greetings, taglines, hidden messages, feature order |
| **Animations** | Timing, easing functions, parallax effects |

## 🔧 Configuration

Copy `.env.example` to `.env` and customize:

```ini
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=your-secret-key
HOST=127.0.0.1
PORT=5000
ENABLE_EASTER_EGGS=true
ENABLE_SESSION_STORAGE=false
```

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=src --cov-report=html

# Open coverage report
open htmlcov/index.html
```

**Current Coverage: 92%** (83 tests passing)

## 📖 Documentation

- **[Architecture](docs/ARCHITECTURE.md)** - System design, data flow, component details
- **[Usage Guide](docs/USAGE.md)** - Installation, configuration, API reference
- **[Suggestions](docs/SUGGESTIONS.md)** - Future improvements and roadmap

## 🌙 Easter Eggs

The Mirror Web includes hidden features:

- 🌟 **Midnight Mode**: Special starfield effect at midnight
- 🍀 **Lucky Session**: Special message for certain session IDs
- 👻 **Whispers**: Random messages appear after idle time
- ⚡ **Glitch**: Rare color inversion effect (1% chance)

## 🛠 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Serve main application |
| `/api/health` | GET | Health check |
| `/api/mirror-config` | POST | Get personalized configuration |
| `/api/session/<id>` | GET | Retrieve existing session |

## 🚢 Deployment

### Docker

```bash
docker build -t mirror-web .
docker run -p 5000:5000 mirror-web
```

### Production (Gunicorn)

```bash
pip install gunicorn
cd src && gunicorn -w 4 -b 0.0.0.0:5000 backend.server:app
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Write tests for your changes
4. Ensure tests pass with 75%+ coverage
5. Submit a pull request

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

---

<p align="center">
  <i>Every reflection is unique. Welcome to your mirror.</i>
</p>
