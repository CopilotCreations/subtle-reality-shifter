# The Mirror Web - Architecture Documentation

## Overview

The Mirror Web is a dynamic web application that creates unique, personalized experiences for each visitor. The system generates subtle variations in visual styling, content, and interactions based on user parameters such as timezone, screen size, and session identity.

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT BROWSER                          │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐ │
│  │ index.html  │  │  style.css  │  │       main.js           │ │
│  │             │  │             │  │                         │ │
│  │ - Structure │  │ - CSS Vars  │  │ - Parameter Collection  │ │
│  │ - Semantic  │  │ - Themes    │  │ - API Communication     │ │
│  │   Markup    │  │ - Responsive│  │ - DOM Manipulation      │ │
│  │ - Sections  │  │ - Animations│  │ - Easter Egg Triggers   │ │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/REST API
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                        FLASK BACKEND                            │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                     server.py                            │   │
│  │  ┌───────────────┐  ┌───────────────┐  ┌─────────────┐  │   │
│  │  │ API Endpoints │  │ Config        │  │ Session     │  │   │
│  │  │               │  │ Generators    │  │ Management  │  │   │
│  │  │ /api/health   │  │               │  │             │  │   │
│  │  │ /api/mirror-  │  │ - Colors      │  │ - ID Gen    │  │   │
│  │  │   config      │  │ - Typography  │  │ - Storage   │  │   │
│  │  │ /api/session/ │  │ - Layout      │  │ - Retrieval │  │   │
│  │  │               │  │ - Content     │  │             │  │   │
│  │  │               │  │ - Animations  │  │             │  │   │
│  │  │               │  │ - Easter Eggs │  │             │  │   │
│  │  └───────────────┘  └───────────────┘  └─────────────┘  │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ (Optional)
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     SESSION STORAGE                             │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  In-Memory Dict / SQLite Database (Optional)            │   │
│  │                                                         │   │
│  │  session_id → { colors, typography, layout, content }   │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

## Directory Structure

```
subtle-reality-shifter/
├── run.py                      # Application entry point
├── requirements.txt            # Python dependencies
├── .env.example                # Environment configuration template
├── .gitignore                  # Git ignore patterns
│
├── .github/
│   └── workflows/
│       └── ci.yml              # CI/CD pipeline configuration
│
├── src/
│   ├── __init__.py
│   │
│   ├── backend/
│   │   ├── __init__.py
│   │   └── server.py           # Flask application and API
│   │
│   └── frontend/
│       ├── index.html          # Main HTML structure
│       ├── style.css           # Dynamic CSS with custom properties
│       └── main.js             # Client-side JavaScript
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py             # Pytest fixtures
│   ├── test_api.py             # API endpoint tests
│   ├── test_config_generation.py # Configuration logic tests
│   └── test_app_factory.py     # Application factory tests
│
└── docs/
    ├── ARCHITECTURE.md         # This file
    ├── USAGE.md                # User guide
    └── SUGGESTIONS.md          # Future improvements
```

## Core Components

### 1. Backend Server (`src/backend/server.py`)

The Flask application that handles all server-side logic:

#### Application Factory Pattern
```python
def create_app(config: Optional[dict] = None) -> Flask:
```
- Creates and configures the Flask application
- Enables CORS for cross-origin requests
- Registers all API endpoints
- Configures session storage

#### API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Serves the main index.html |
| `/api/health` | GET | Health check endpoint |
| `/api/mirror-config` | POST | Generates mirror configuration |
| `/api/session/<id>` | GET | Retrieves existing session |

#### Configuration Generators

Each generator produces a specific aspect of the mirror configuration:

1. **`generate_color_config()`** - Color scheme variations
   - Hue shift (-10° to +10°)
   - Saturation adjustment (-5% to +5%)
   - Lightness adjustment (time-based)
   - Theme selection (dark/warm/neutral/cool)

2. **`generate_typography_config()`** - Typography variations
   - Font weight adjustments
   - Letter spacing (-0.02em to +0.02em)
   - Line height (1.45 to 1.65)
   - Size scaling

3. **`generate_layout_config()`** - Layout variations
   - Margin/padding scaling
   - Border radius (4px to 12px)
   - Position micro-adjustments
   - Grid gap variations

4. **`generate_content_config()`** - Content variations
   - Time-based greetings
   - Random taglines
   - Hidden messages (probability-based)
   - Feature ordering

5. **`generate_animation_config()`** - Animation variations
   - Transition duration
   - Easing functions
   - Hover effects
   - Parallax settings

6. **`generate_easter_eggs()`** - Special effects
   - Color inversion (1% chance)
   - Midnight mode (00:00-01:00)
   - Lucky session (session ID starts with 'a')
   - Whisper messages (10% chance)

### 2. Frontend

#### HTML (`src/frontend/index.html`)
- Semantic HTML5 structure
- Loading overlay with spinner
- Multiple content sections (hero, about, features, experience)
- Easter egg containers
- Accessibility-friendly markup

#### CSS (`src/frontend/style.css`)
- CSS Custom Properties for dynamic values
- Theme classes (dark, warm, neutral, cool)
- Responsive design (mobile, tablet, desktop)
- Animation keyframes
- Utility classes

Key CSS variables:
```css
:root {
    --hue-shift: 0deg;
    --saturation-adjust: 0%;
    --lightness-adjust: 0%;
    --accent-hue: 240;
    --font-size-scale: 1;
    --margin-scale: 1;
    --transition-duration: 0.3s;
    /* ... more */
}
```

#### JavaScript (`src/frontend/main.js`)
- `MirrorWeb` object with all functionality
- Parameter collection from browser
- API communication
- CSS variable manipulation
- Easter egg trigger system
- Event handling

## Data Flow

### 1. Initial Page Load
```
Browser → GET / → Flask → index.html
                         ↓
         Load CSS + JS (static files)
                         ↓
         main.js DOMContentLoaded
                         ↓
         collectUserParams()
                         ↓
         POST /api/mirror-config
                         ↓
         generateMirrorConfig()
                         ↓
         Apply config to DOM/CSS
                         ↓
         Setup easter egg triggers
                         ↓
         Reveal app (hide loading)
```

### 2. Configuration Generation Flow
```
User Parameters
    │
    ├─ timezone ────────┐
    ├─ screenWidth ─────┤
    ├─ screenHeight ────┼───► generate_session_id()
    └─ userAgent ───────┘           │
                                    ▼
                           16-char hex ID (SHA-256)
                                    │
                                    ▼
                    Use session_id as random seed
                                    │
        ┌───────────────────────────┼───────────────────────────┐
        ▼                           ▼                           ▼
   Time-based              Screen-based                  Session-based
   └─ is_night             └─ is_mobile                  └─ seed for
   └─ is_morning           └─ is_tablet                     randomness
   └─ is_afternoon         └─ is_large_screen
   └─ is_evening
        │                           │                           │
        └───────────────────────────┴───────────────────────────┘
                                    │
                                    ▼
                          Generate all configs:
                          ├─ colors
                          ├─ typography
                          ├─ layout
                          ├─ content
                          ├─ animations
                          └─ easterEggs
```

## Key Design Decisions

### 1. Reproducible Randomness
- Session ID is used as a seed for Python's `random.Random()`
- Same session ID always produces the same configuration
- Allows consistent experience within a session

### 2. Subtle Variations
- All variations are designed to be subtle, not jarring
- Hue shifts: ±10° (barely noticeable)
- Size scales: 98-102% (slight adjustments)
- Position offsets: ±3 pixels (micro-adjustments)

### 3. CSS Custom Properties
- All dynamic values are CSS variables
- JavaScript only needs to set variable values
- CSS handles all actual styling
- Easy to debug and modify

### 4. Progressive Enhancement
- Page is functional without JavaScript
- Configuration failures show default experience
- Easter eggs are opt-in (configurable)

### 5. Stateless by Default
- Session storage is optional
- Default mode requires no database
- Easy to deploy and scale

## Security Considerations

1. **No Sensitive Data Collection**
   - Only browser-accessible parameters collected
   - No PII stored or transmitted

2. **Session ID Generation**
   - Uses SHA-256 hashing
   - Includes timestamp and random component
   - Not guessable

3. **CORS Configuration**
   - Enabled for API endpoints
   - Configure appropriately for production

4. **Secret Key**
   - Must be changed from default in production
   - Use environment variables

## Performance Considerations

1. **Single API Call**
   - Only one request needed to get configuration
   - Configuration applied in single batch

2. **CSS Variables**
   - Browser handles rendering efficiently
   - No repeated DOM manipulations

3. **Lazy Easter Eggs**
   - Easter eggs set up but not triggered immediately
   - Event-based activation

4. **Minimal Dependencies**
   - Flask (lightweight)
   - Flask-CORS (minimal overhead)
   - No heavy frameworks

## Testing Strategy

### Unit Tests
- Configuration generators
- Session ID generation
- Individual function behavior

### Integration Tests
- API endpoint responses
- End-to-end configuration flow
- Session persistence

### Coverage Target
- Minimum 75% code coverage
- Focus on configuration logic
- Edge cases for time/screen detection
