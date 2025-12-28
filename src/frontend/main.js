/**
 * The Mirror Web - Main JavaScript
 * 
 * Handles dynamic configuration loading, DOM manipulation,
 * and subtle reality-shifting effects.
 */

// Configuration and state
const MirrorWeb = {
    config: null,
    sessionId: null,
    apiBase: window.location.origin,
    idleTimer: null,
    scrollHandler: null,
    
    /**
     * Initialize the Mirror Web experience
     */
    async init() {
        try {
            // Collect user parameters
            const userParams = this.collectUserParams();
            
            // Fetch mirror configuration from backend
            const response = await this.fetchMirrorConfig(userParams);
            
            this.sessionId = response.sessionId;
            this.config = response.config;
            
            // Apply all configurations
            this.applyColorConfig(this.config.colors);
            this.applyTypographyConfig(this.config.typography);
            this.applyLayoutConfig(this.config.layout);
            this.applyContentConfig(this.config.content);
            this.applyAnimationConfig(this.config.animations);
            this.updateExperienceDetails(this.config.metadata);
            
            // Set up easter eggs
            if (this.config.easterEggs && this.config.easterEggs.length > 0) {
                this.setupEasterEggs(this.config.easterEggs);
            }
            
            // Display hidden messages
            this.displayHiddenMessages(this.config.content.hiddenMessages);
            
            // Show/hide secondary content
            this.toggleSecondaryContent(this.config.content.showSecondaryContent);
            
            // Reorder features
            this.reorderFeatures(this.config.content.featureOrder);
            
            // Hide loading overlay and show app
            this.revealApp();
            
            // Set up event listeners
            this.setupEventListeners();
            
        } catch (error) {
            console.error('Failed to initialize Mirror Web:', error);
            // Show app anyway with defaults
            this.revealApp();
        }
    },
    
    /**
     * Collect user parameters for configuration generation
     */
    collectUserParams() {
        const timezone = Intl.DateTimeFormat().resolvedOptions().timeZone || 'UTC';
        const screenWidth = window.innerWidth;
        const screenHeight = window.innerHeight;
        const userAgent = navigator.userAgent;
        const storedSessionId = sessionStorage.getItem('mirrorSessionId');
        
        return {
            timezone,
            screenWidth,
            screenHeight,
            userAgent,
            sessionId: storedSessionId
        };
    },
    
    /**
     * Fetch mirror configuration from the backend API
     */
    async fetchMirrorConfig(params) {
        const response = await fetch(`${this.apiBase}/api/mirror-config`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(params)
        });
        
        if (!response.ok) {
            throw new Error(`API error: ${response.status}`);
        }
        
        const data = await response.json();
        
        // Store session ID
        sessionStorage.setItem('mirrorSessionId', data.sessionId);
        
        return data;
    },
    
    /**
     * Apply color configuration to CSS custom properties
     */
    applyColorConfig(colors) {
        const root = document.documentElement;
        
        root.style.setProperty('--hue-shift', `${colors.hueShift}deg`);
        root.style.setProperty('--saturation-adjust', `${colors.saturationAdjust}%`);
        root.style.setProperty('--lightness-adjust', `${colors.lightnessAdjust}%`);
        root.style.setProperty('--accent-hue', colors.accentHue);
        root.style.setProperty('--shadow-intensity', colors.shadowIntensity);
        
        // Apply theme class
        document.body.classList.remove('theme-dark', 'theme-warm', 'theme-cool', 'theme-neutral');
        document.body.classList.add(`theme-${colors.baseTheme}`);
        
        // Apply background opacity (subtle transparency effect)
        root.style.setProperty('--bg-opacity', colors.backgroundOpacity);
    },
    
    /**
     * Apply typography configuration
     */
    applyTypographyConfig(typography) {
        const root = document.documentElement;
        
        root.style.setProperty('--font-size-scale', typography.sizeScale);
        root.style.setProperty('--letter-spacing', typography.letterSpacing);
        root.style.setProperty('--line-height', typography.lineHeight);
        root.style.setProperty('--weight-adjust', typography.weightAdjust);
        
        // Apply heading style
        if (typography.headingStyle === 'small-caps') {
            document.querySelectorAll('.section-title, .hero-title').forEach(el => {
                el.style.fontVariant = 'small-caps';
            });
        }
    },
    
    /**
     * Apply layout configuration
     */
    applyLayoutConfig(layout) {
        const root = document.documentElement;
        
        root.style.setProperty('--margin-scale', layout.marginScale);
        root.style.setProperty('--padding-scale', layout.paddingScale);
        root.style.setProperty('--border-radius-base', `${layout.borderRadiusBase}px`);
        root.style.setProperty('--max-width-adjust', `${layout.maxWidthAdjust}px`);
        root.style.setProperty('--grid-gap', `${layout.gridGap}px`);
        
        // Apply position offsets
        const offsets = layout.positionOffsets;
        root.style.setProperty('--header-offset-x', `${offsets.header.x}px`);
        root.style.setProperty('--header-offset-y', `${offsets.header.y}px`);
        root.style.setProperty('--hero-offset-x', `${offsets.hero.x}px`);
        root.style.setProperty('--hero-offset-y', `${offsets.hero.y}px`);
        root.style.setProperty('--content-offset-x', `${offsets.content.x}px`);
        root.style.setProperty('--content-offset-y', `${offsets.content.y}px`);
        root.style.setProperty('--footer-offset-x', `${offsets.footer.x}px`);
        root.style.setProperty('--footer-offset-y', `${offsets.footer.y}px`);
    },
    
    /**
     * Apply content configuration
     */
    applyContentConfig(content) {
        // Update greeting
        const greetingEl = document.getElementById('greeting');
        if (greetingEl) {
            greetingEl.textContent = content.greeting;
        }
        
        // Update tagline
        const taglineEl = document.getElementById('tagline');
        if (taglineEl) {
            taglineEl.textContent = content.tagline;
        }
        
        // Update session IDs
        const sessionIdEl = document.getElementById('session-id');
        const footerSessionIdEl = document.getElementById('footer-session-id');
        
        if (sessionIdEl) {
            sessionIdEl.textContent = this.sessionId;
        }
        if (footerSessionIdEl) {
            footerSessionIdEl.textContent = this.sessionId;
        }
    },
    
    /**
     * Apply animation configuration
     */
    applyAnimationConfig(animations) {
        const root = document.documentElement;
        
        root.style.setProperty('--transition-duration', `${animations.transitionDuration}s`);
        root.style.setProperty('--easing', animations.easing);
        root.style.setProperty('--hover-scale', animations.hoverScale);
        root.style.setProperty('--fade-in-delay', `${animations.fadeInDelay}s`);
        root.style.setProperty('--stagger-delay', `${animations.staggerDelay}s`);
        
        // Set up parallax if enabled
        if (animations.enableParallax) {
            this.setupParallax(animations.parallaxIntensity);
        }
    },
    
    /**
     * Update the experience details section
     */
    updateExperienceDetails(metadata) {
        const themeValue = document.getElementById('theme-value');
        const timeValue = document.getElementById('time-value');
        const viewportValue = document.getElementById('viewport-value');
        const variantValue = document.getElementById('variant-value');
        
        if (themeValue && this.config.colors) {
            themeValue.textContent = this.config.colors.baseTheme.charAt(0).toUpperCase() + 
                                     this.config.colors.baseTheme.slice(1);
        }
        
        if (timeValue) {
            if (metadata.isNight) timeValue.textContent = 'Night';
            else if (metadata.isMorning) timeValue.textContent = 'Morning';
            else if (metadata.isAfternoon) timeValue.textContent = 'Afternoon';
            else if (metadata.isEvening) timeValue.textContent = 'Evening';
        }
        
        if (viewportValue) {
            if (metadata.isMobile) viewportValue.textContent = 'Mobile';
            else if (metadata.isTablet) viewportValue.textContent = 'Tablet';
            else if (metadata.isLargeScreen) viewportValue.textContent = 'Large Screen';
            else viewportValue.textContent = 'Desktop';
        }
        
        if (variantValue && this.config.content) {
            variantValue.textContent = this.config.content.contentVariant;
        }
    },
    
    /**
     * Set up easter egg triggers
     */
    setupEasterEggs(easterEggs) {
        easterEggs.forEach(egg => {
            switch (egg.trigger) {
                case 'immediate':
                    this.triggerEasterEgg(egg);
                    break;
                    
                case 'scroll':
                    this.scrollHandler = () => {
                        const scrollPercent = (window.scrollY / (document.body.scrollHeight - window.innerHeight)) * 100;
                        if (scrollPercent >= egg.threshold) {
                            this.triggerEasterEgg(egg);
                            window.removeEventListener('scroll', this.scrollHandler);
                        }
                    };
                    window.addEventListener('scroll', this.scrollHandler);
                    break;
                    
                case 'idle':
                    this.idleTimer = setTimeout(() => {
                        this.triggerEasterEgg(egg);
                    }, egg.delay * 1000);
                    
                    // Reset timer on interaction
                    const resetIdle = () => {
                        clearTimeout(this.idleTimer);
                        this.idleTimer = setTimeout(() => {
                            this.triggerEasterEgg(egg);
                        }, egg.delay * 1000);
                    };
                    
                    document.addEventListener('mousemove', resetIdle, { passive: true });
                    document.addEventListener('keydown', resetIdle, { passive: true });
                    break;
            }
        });
    },
    
    /**
     * Trigger a specific easter egg
     */
    triggerEasterEgg(egg) {
        const container = document.getElementById('easter-egg-container');
        if (!container) return;
        
        switch (egg.type) {
            case 'colorInversion':
                document.body.style.filter = 'invert(1)';
                setTimeout(() => {
                    document.body.style.filter = '';
                    this.applyColorConfig(this.config.colors);
                }, egg.duration);
                break;
                
            case 'midnightMode':
                this.createStarfield(container);
                break;
                
            case 'luckySession':
                this.showEasterEggMessage(container, egg.message);
                break;
                
            case 'whisper':
                this.showWhisper(container, egg.message);
                break;
        }
    },
    
    /**
     * Create a starfield effect
     */
    createStarfield(container) {
        const starfield = document.createElement('div');
        starfield.className = 'starfield';
        
        for (let i = 0; i < 100; i++) {
            const star = document.createElement('div');
            star.className = 'star';
            star.style.left = `${Math.random() * 100}%`;
            star.style.top = `${Math.random() * 100}%`;
            star.style.animationDelay = `${Math.random() * 2}s`;
            starfield.appendChild(star);
        }
        
        container.appendChild(starfield);
        
        // Fade out after 5 seconds
        setTimeout(() => {
            starfield.style.opacity = '0';
            starfield.style.transition = 'opacity 2s';
            setTimeout(() => starfield.remove(), 2000);
        }, 5000);
    },
    
    /**
     * Show an easter egg message overlay
     */
    showEasterEggMessage(container, message) {
        const overlay = document.createElement('div');
        overlay.className = 'easter-egg-overlay';
        overlay.innerHTML = `<div class="easter-egg-message">${message}</div>`;
        container.appendChild(overlay);
        
        setTimeout(() => overlay.classList.add('active'), 100);
        setTimeout(() => {
            overlay.classList.remove('active');
            setTimeout(() => overlay.remove(), 500);
        }, 3000);
    },
    
    /**
     * Show a whisper message
     */
    showWhisper(container, message) {
        const whisper = document.createElement('div');
        whisper.className = 'whisper';
        whisper.textContent = message;
        container.appendChild(whisper);
        
        setTimeout(() => whisper.remove(), 5000);
    },
    
    /**
     * Display hidden messages
     */
    displayHiddenMessages(messages) {
        if (!messages || messages.length === 0) return;
        
        const container = document.getElementById('hidden-messages');
        if (!container) return;
        
        messages.forEach((msg, index) => {
            setTimeout(() => {
                const msgEl = document.createElement('div');
                msgEl.className = 'hidden-message';
                msgEl.textContent = msg;
                container.appendChild(msgEl);
            }, 3000 + (index * 2000));
        });
    },
    
    /**
     * Toggle secondary content visibility
     */
    toggleSecondaryContent(show) {
        const section = document.getElementById('secondary-content');
        if (section) {
            section.classList.toggle('hidden', !show);
        }
    },
    
    /**
     * Reorder feature cards based on configuration
     */
    reorderFeatures(order) {
        const grid = document.getElementById('features-grid');
        if (!grid || !order) return;
        
        const cards = Array.from(grid.querySelectorAll('.feature-card'));
        const cardMap = {};
        
        cards.forEach(card => {
            const feature = card.dataset.feature;
            if (feature) {
                cardMap[feature] = card;
            }
        });
        
        order.forEach(feature => {
            if (cardMap[feature]) {
                grid.appendChild(cardMap[feature]);
            }
        });
    },
    
    /**
     * Set up parallax scrolling effect
     */
    setupParallax(intensity) {
        const parallaxElements = document.querySelectorAll('.hero-content, .mirror-frame');
        
        window.addEventListener('scroll', () => {
            const scrollY = window.scrollY;
            
            parallaxElements.forEach(el => {
                el.style.transform = `translateY(${scrollY * intensity}px)`;
            });
        }, { passive: true });
    },
    
    /**
     * Reveal the app after loading
     */
    revealApp() {
        const loadingOverlay = document.getElementById('loading-overlay');
        const app = document.getElementById('app');
        
        if (loadingOverlay) {
            loadingOverlay.classList.add('hidden');
        }
        
        if (app) {
            app.classList.remove('hidden');
        }
    },
    
    /**
     * Set up event listeners
     */
    setupEventListeners() {
        // Refresh button - shift reality
        const refreshBtn = document.getElementById('refresh-btn');
        if (refreshBtn) {
            refreshBtn.addEventListener('click', () => {
                sessionStorage.removeItem('mirrorSessionId');
                window.location.reload();
            });
        }
        
        // Explore button - smooth scroll to about section
        const exploreBtn = document.getElementById('explore-btn');
        if (exploreBtn) {
            exploreBtn.addEventListener('click', () => {
                document.getElementById('about')?.scrollIntoView({ behavior: 'smooth' });
            });
        }
    },
    
    /**
     * Clean up resources
     */
    cleanup() {
        if (this.idleTimer) {
            clearTimeout(this.idleTimer);
        }
        if (this.scrollHandler) {
            window.removeEventListener('scroll', this.scrollHandler);
        }
    }
};

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    MirrorWeb.init();
});

// Clean up on page unload
window.addEventListener('beforeunload', () => {
    MirrorWeb.cleanup();
});

// Export for testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = MirrorWeb;
}
