## 13.3 Configuration Details

### 13.3.1 System Configuration

#### Primary Configuration File: `pyproject.toml`
```toml
[project]
name = "mindguard-mental-health"
version = "1.0.0"
description = "AI-Powered Mental Health Support System"
authors = [{name = "M.Tech Dissertation Project", email = "research@university.edu"}]
license = {text = "MIT"}
readme = "README.md"
requires-python = ">=3.11"
keywords = ["mental-health", "depression", "nlp", "machine-learning", "crisis-intervention"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Healthcare Industry",
    "Topic :: Scientific/Engineering :: Medical Science Apps.",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
]

dependencies = [
    # Web Framework
    "flask>=3.1.2",
    "flask-sqlalchemy>=3.1.1",
    "werkzeug>=3.1.3",
    "gunicorn>=23.0.0",
    
    # Data Processing & ML
    "numpy>=2.3.3",
    "scikit-learn>=1.7.2",
    "nltk>=3.9.1",
    
    # Visualization & Reporting
    "matplotlib>=3.10.6",
    "seaborn>=0.13.2",
    "reportlab>=4.4.3",
    "weasyprint>=66.0",
    
    # Database & Validation
    "sqlalchemy>=2.0.43",
    "psycopg2-binary>=2.9.10",
    "email-validator>=2.3.0",
    
    # Testing & Development
    "pytest>=8.4.2",
]

[project.optional-dependencies]
dev = [
    "black>=23.0.0",
    "flake8>=6.0.0",
    "mypy>=1.0.0",
    "pytest-cov>=4.0.0",
    "pre-commit>=3.0.0",
]

[project.urls]
Homepage = "https://github.com/university/mindguard"
Documentation = "https://mindguard-docs.example.com"
Repository = "https://github.com/university/mindguard.git"
Issues = "https://github.com/university/mindguard/issues"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = [
    "--strict-markers",
    "--strict-config",
    "--cov=.",
    "--cov-report=term-missing",
    "--cov-report=html",
    "--cov-report=xml",
]

[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
extend-exclude = '''
/(
  migrations
)/
'''

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
disallow_incomplete_defs = true
check_untyped_defs = true
disallow_untyped_decorators = true
no_implicit_optional = true
warn_redundant_casts = true
warn_unused_ignores = true
warn_no_return = true
warn_unreachable = true
strict_equality = true
```

### 13.3.2 Application Configuration

#### Environment Variables Configuration
```bash
# Database Configuration
DATABASE_URL=sqlite:///depression_prediction.db
# For production: postgresql://user:password@localhost/mindguard_db

# Security Configuration
SESSION_SECRET=your-secure-session-key-here
FLASK_ENV=production
FLASK_DEBUG=False

# Logging Configuration
LOG_LEVEL=INFO
LOG_FILE=logs/mindguard.log

# External Service Configuration
CRISIS_API_KEY=your-crisis-service-api-key
NOTIFICATION_SERVICE_URL=https://api.notification-service.com

# Performance Configuration
MAX_CONTENT_LENGTH=16777216  # 16MB max file size
PERMANENT_SESSION_LIFETIME=3600  # 1 hour session timeout

# Feature Flags
ENABLE_VOICE_ANALYSIS=True
ENABLE_FACIAL_ANALYSIS=True
ENABLE_HEART_RATE_ANALYSIS=True
ENABLE_CRISIS_DETECTION=True
ENABLE_MULTI_MODAL_ANALYSIS=True

# Model Configuration
DEPRESSION_MODEL_THRESHOLD=0.5
CRISIS_DETECTION_SENSITIVITY=0.8
EMOTION_DETECTION_CONFIDENCE=0.6

# Compliance Configuration
HIPAA_MODE=True
DATA_RETENTION_DAYS=2555  # 7 years
ANONYMIZATION_ENABLED=True
AUDIT_LOGGING_ENABLED=True
```

#### Flask Application Configuration
```python
# config.py
import os
from datetime import timedelta

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SESSION_SECRET') or 'mental-health-depression-prediction-2024'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///depression_prediction.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Security settings
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = timedelta(hours=1)
    
    # File upload settings
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    UPLOAD_FOLDER = 'uploads'
    ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}
    
    # Logging configuration
    LOG_TO_STDOUT = os.environ.get('LOG_TO_STDOUT')
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
    
    # Feature flags
    ENABLE_VOICE_ANALYSIS = os.environ.get('ENABLE_VOICE_ANALYSIS', 'True').lower() == 'true'
    ENABLE_FACIAL_ANALYSIS = os.environ.get('ENABLE_FACIAL_ANALYSIS', 'True').lower() == 'true'
    ENABLE_HEART_RATE_ANALYSIS = os.environ.get('ENABLE_HEART_RATE_ANALYSIS', 'True').lower() == 'true'
    
    # Model configuration
    DEPRESSION_THRESHOLD = float(os.environ.get('DEPRESSION_MODEL_THRESHOLD', 0.5))
    CRISIS_SENSITIVITY = float(os.environ.get('CRISIS_DETECTION_SENSITIVITY', 0.8))
    
    # Compliance settings
    HIPAA_MODE = os.environ.get('HIPAA_MODE', 'True').lower() == 'true'
    DATA_RETENTION_DAYS = int(os.environ.get('DATA_RETENTION_DAYS', 2555))

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get('DEV_DATABASE_URL') or 'sqlite:///dev_depression_prediction.db'
    LOG_LEVEL = 'DEBUG'

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False
    LOG_LEVEL = 'WARNING'

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'postgresql://user:password@localhost/mindguard_db'
    
    # Production security settings
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Strict'
    
    # Production logging
    LOG_TO_STDOUT = True

config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
```

### 13.3.3 Database Configuration

#### SQLAlchemy Configuration
```python
# database_config.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import os

# Database configuration based on environment
def get_database_config():
    """Get database configuration based on environment"""
    database_url = os.environ.get('DATABASE_URL')
    
    if not database_url:
        # Default to SQLite for development
        database_url = 'sqlite:///depression_prediction.db'
    
    engine_config = {
        'sqlite': {
            'connect_args': {
                'check_same_thread': False,
                'timeout': 20
            },
            'poolclass': StaticPool,
            'echo': False
        },
        'postgresql': {
            'pool_size': 10,
            'max_overflow': 20,
            'pool_recycle': 3600,
            'pool_pre_ping': True,
            'echo': False
        }
    }
    
    # Determine database type
    if database_url.startswith('sqlite'):
        config = engine_config['sqlite']
    elif database_url.startswith('postgresql'):
        config = engine_config['postgresql']
    else:
        config = engine_config['sqlite']  # Default to SQLite config
    
    return database_url, config

# Create engine with appropriate configuration
database_url, engine_config = get_database_config()
engine = create_engine(database_url, **engine_config)

# Session configuration
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Database dependency for Flask
def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### 13.3.4 Model Configuration

#### Depression Prediction Model Configuration
```python
# model_config.py
from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class DepressionModelConfig:
    """Configuration for depression prediction model"""
    
    # Model thresholds
    depression_threshold: float = 0.5
    high_risk_threshold: float = 0.7
    crisis_threshold: float = 0.8
    
    # Feature weights
    lexical_weight: float = 0.4
    semantic_weight: float = 0.3
    syntactic_weight: float = 0.2
    pragmatic_weight: float = 0.1
    
    # Clinical indicator weights
    hopelessness_weight: float = 0.9
    worthlessness_weight: float = 0.85
    fatigue_weight: float = 0.7
    isolation_weight: float = 0.8
    self_harm_weight: float = 1.0
    
    # Text analysis parameters
    min_text_length: int = 10
    max_text_length: int = 5000
    sentence_complexity_threshold: float = 0.6
    
    # Confidence calculation
    confidence_threshold: float = 0.6
    min_indicators_for_confidence: int = 3
    
    # Risk level definitions
    risk_levels: Dict[str, tuple] = {
        'minimal': (0.0, 0.2),
        'low': (0.2, 0.4),
        'moderate': (0.4, 0.6),
        'high': (0.6, 0.8),
        'crisis': (0.8, 1.0)
    }

@dataclass
class EmotionModelConfig:
    """Configuration for emotion detection model"""
    
    # Emotion categories
    emotions: List[str] = None
    
    # Detection thresholds
    emotion_threshold: float = 0.3
    dominant_emotion_threshold: float = 0.4
    
    # Intensity modifiers
    negation_multiplier: float = -0.8
    intensifier_multiplier: float = 1.5
    diminisher_multiplier: float = 0.7
    
    # Pattern weights
    lexical_weight: float = 0.6
    pattern_weight: float = 0.4
    
    def __post_init__(self):
        if self.emotions is None:
            self.emotions = ['joy', 'sadness', 'anger', 'fear', 'disgust', 'surprise']

@dataclass
class CrisisModelConfig:
    """Configuration for crisis detection model"""
    
    # Crisis detection sensitivity
    sensitivity: float = 0.8
    specificity: float = 0.9
    
    # Immediate action thresholds
    immediate_action_threshold: float = 0.9
    emergency_threshold: float = 0.8
    
    # Keyword severity weights
    critical_keywords_weight: float = 1.0
    high_keywords_weight: float = 0.7
    moderate_keywords_weight: float = 0.4
    
    # Response time targets
    critical_response_time: int = 0  # Immediate
    high_response_time: int = 300   # 5 minutes
    moderate_response_time: int = 3600  # 1 hour

# Global configuration instances
DEPRESSION_CONFIG = DepressionModelConfig()
EMOTION_CONFIG = EmotionModelConfig()
CRISIS_CONFIG = CrisisModelConfig()
```

### 13.3.5 Security Configuration

#### Security Settings Configuration
```python
# security_config.py
from cryptography.fernet import Fernet
import os
import secrets

class SecurityConfig:
    """Security configuration for the application"""
    
    # Encryption settings
    ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY') or Fernet.generate_key().decode()
    ENCRYPTION_ALGORITHM = 'Fernet'
    
    # Session security
    SESSION_TIMEOUT = 3600  # 1 hour
    MAX_LOGIN_ATTEMPTS = 5
    LOCKOUT_DURATION = 900  # 15 minutes
    
    # Password security
    PASSWORD_MIN_LENGTH = 12
    PASSWORD_REQUIRE_UPPERCASE = True
    PASSWORD_REQUIRE_LOWERCASE = True
    PASSWORD_REQUIRE_NUMBERS = True
    PASSWORD_REQUIRE_SPECIAL = True
    
    # API security
    API_RATE_LIMIT = '100/hour'
    API_KEY_LENGTH = 32
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or secrets.token_urlsafe(32)
    JWT_ACCESS_TOKEN_EXPIRES = 3600  # 1 hour
    
    # Data protection
    DATA_ENCRYPTION_AT_REST = True
    DATA_ENCRYPTION_IN_TRANSIT = True
    ANONYMIZATION_ENABLED = True
    
    # Audit logging
    AUDIT_LOG_ENABLED = True
    AUDIT_LOG_RETENTION_DAYS = 2555  # 7 years
    AUDIT_SENSITIVE_OPERATIONS = True
    
    # HIPAA compliance
    HIPAA_MODE = os.environ.get('HIPAA_MODE', 'True').lower() == 'true'
    HIPAA_AUDIT_LOGGING = True
    HIPAA_DATA_MINIMIZATION = True
    
    # CORS settings
    CORS_ORIGINS = ['https://mindguard.example.com']
    CORS_METHODS = ['GET', 'POST', 'PUT', 'DELETE']
    CORS_ALLOW_CREDENTIALS = True
    
    # Content Security Policy
    CSP_ENABLED = True
    CSP_DIRECTIVES = {
        'default-src': "'self'",
        'script-src': "'self' 'unsafe-inline' https://cdn.jsdelivr.net",
        'style-src': "'self' 'unsafe-inline' https://fonts.googleapis.com",
        'font-src': "'self' https://fonts.gstatic.com",
        'img-src': "'self' data: https:",
        'connect-src': "'self' https://api.crisis-service.com"
    }

# Initialize security configuration
security_config = SecurityConfig()
```

### 13.3.6 Logging Configuration

#### Logging Setup Configuration
```python
# logging_config.py
import logging
import logging.handlers
import os
from datetime import datetime

def setup_logging(app):
    """Setup comprehensive logging configuration"""
    
    # Create logs directory if it doesn't exist
    if not os.path.exists('logs'):
        os.mkdir('logs')
    
    # Log format
    formatter = logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    )
    
    # File handler for general logs
    file_handler = logging.handlers.RotatingFileHandler(
        'logs/mindguard.log',
        maxBytes=10240000,  # 10MB
        backupCount=10
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.INFO)
    
    # Error file handler
    error_handler = logging.handlers.RotatingFileHandler(
        'logs/errors.log',
        maxBytes=10240000,
        backupCount=10
    )
    error_handler.setFormatter(formatter)
    error_handler.setLevel(logging.ERROR)
    
    # Security audit log handler
    security_handler = logging.handlers.RotatingFileHandler(
        'logs/security.log',
        maxBytes=10240000,
        backupCount=10
    )
    security_handler.setFormatter(formatter)
    security_handler.setLevel(logging.WARNING)
    
    # Console handler for development
    if app.debug:
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        console_handler.setLevel(logging.DEBUG)
        app.logger.addHandler(console_handler)
    
    # Add handlers to app logger
    app.logger.addHandler(file_handler)
    app.logger.addHandler(error_handler)
    app.logger.addHandler(security_handler)
    
    # Set log level
    log_level = os.environ.get('LOG_LEVEL', 'INFO')
    app.logger.setLevel(getattr(logging, log_level))
    
    app.logger.info('MindGuard application startup')

# Security audit logger
security_logger = logging.getLogger('security')
security_handler = logging.FileHandler('logs/security_audit.log')
security_handler.setFormatter(logging.Formatter(
    '%(asctime)s SECURITY: %(message)s [%(pathname)s:%(lineno)d]'
))
security_logger.addHandler(security_handler)
security_logger.setLevel(logging.WARNING)

# Clinical audit logger
clinical_logger = logging.getLogger('clinical')
clinical_handler = logging.FileHandler('logs/clinical_audit.log')
clinical_handler.setFormatter(logging.Formatter(
    '%(asctime)s CLINICAL: %(message)s [%(pathname)s:%(lineno)d]'
))
clinical_logger.addHandler(clinical_handler)
clinical_logger.setLevel(logging.INFO)
```

### 13.3.7 Deployment Configuration

#### Docker Configuration
```dockerfile
# Dockerfile
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY pyproject.toml .
RUN pip install --no-cache-dir -e .

# Copy application code
COPY . .

# Create non-root user
RUN useradd --create-home --shell /bin/bash app \
    && chown -R app:app /app
USER app

# Expose port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:5000/health || exit 1

# Start application
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "--timeout", "120", "app:app"]
```

#### Docker Compose Configuration
```yaml
# docker-compose.yml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URL=postgresql://mindguard:password@db:5432/mindguard_db
      - REDIS_URL=redis://redis:6379/0
      - FLASK_ENV=production
    depends_on:
      - db
      - redis
    volumes:
      - ./logs:/app/logs
      - ./uploads:/app/uploads
    restart: unless-stopped

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=mindguard_db
      - POSTGRES_USER=mindguard
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./backups:/backups
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    restart: unless-stopped

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - web
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
```

#### Nginx Configuration
```nginx
# nginx.conf
events {
    worker_connections 1024;
}

http {
    upstream app {
        server web:5000;
    }

    # Rate limiting
    limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;
    limit_req_zone $binary_remote_addr zone=login:10m rate=1r/s;

    server {
        listen 80;
        server_name mindguard.example.com;
        return 301 https://$server_name$request_uri;
    }

    server {
        listen 443 ssl http2;
        server_name mindguard.example.com;

        # SSL configuration
        ssl_certificate /etc/nginx/ssl/cert.pem;
        ssl_certificate_key /etc/nginx/ssl/key.pem;
        ssl_protocols TLSv1.2 TLSv1.3;
        ssl_ciphers ECDHE-RSA-AES256-GCM-SHA512:DHE-RSA-AES256-GCM-SHA512;

        # Security headers
        add_header X-Frame-Options DENY;
        add_header X-Content-Type-Options nosniff;
        add_header X-XSS-Protection "1; mode=block";
        add_header Strict-Transport-Security "max-age=31536000; includeSubDomains";

        # Content Security Policy
        add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self';";

        # Application routes
        location / {
            limit_req zone=api burst=20 nodelay;
            proxy_pass http://app;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        # Login rate limiting
        location /login {
            limit_req zone=login burst=5 nodelay;
            proxy_pass http://app;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        # Static files
        location /static {
            alias /app/static;
            expires 1y;
            add_header Cache-Control "public, immutable";
        }
    }
}
```

This comprehensive configuration documentation covers all aspects of system setup, from development to production deployment, including security, database, model, and compliance configurations.
