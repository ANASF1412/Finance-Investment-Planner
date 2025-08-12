import mongoengine
import dotenv
import os
import logging

# Load environment variables
dotenv.load_dotenv()

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-default-key-for-development')

ALLOWED_HOSTS = ['localhost', '127.0.0.1']
DEBUG = True

# Configure MongoDB logging to suppress heartbeat messages
class HeartbeatFilter(logging.Filter):
    def filter(self, record):
        return not ('heartbeat' in record.getMessage().lower() or 
                    'topology' in record.getMessage().lower() or
                    '$oid' in record.getMessage().lower())

# Set MongoDB logger to WARNING level
logging.getLogger('pymongo').setLevel(logging.WARNING)
logging.getLogger('mongoengine').setLevel(logging.WARNING)

# Add our custom filter to the pymongo logger
pymongo_logger = logging.getLogger('pymongo')
pymongo_logger.addFilter(HeartbeatFilter())

# MongoDB connection with logging disabled
# Since we're using mongoengine, we need to connect to MongoDB
# For local development, we'll use a local MongoDB instance
mongoengine.connect('finance_planner_db', tz_aware=True)
ROOT_URLCONF = 'core.urls'

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.humanize',
    'planner',
]
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(os.path.dirname(os.path.dirname(__file__)), 'db.sqlite3'),
    }
}

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'filters': {
        'heartbeat_filter': {
            '()': 'core.settings.HeartbeatFilter',
        },
    },
    'formatters': {
        'simple': {
            'format': '%(levelname)s: %(message)s',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
            'filters': ['heartbeat_filter'],
            'level': 'INFO',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False,
        },
        'pymongo': {
            'handlers': ['console'],
            'level': 'WARNING',
            'propagate': False,
        },
        'mongoengine': {
            'handlers': ['console'],
            'level': 'WARNING',
            'propagate': False,
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
}

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static'),
]

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

