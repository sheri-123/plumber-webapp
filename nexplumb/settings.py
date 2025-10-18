from pathlib import Path
import os
from dotenv import load_dotenv

# ---------------- Load .env ---------------- #
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")  # ✅ Load environment variables

# ---------------- Security ---------------- #
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "replace-this-with-a-secure-key")
DEBUG = os.getenv("DEBUG", "True").lower() == "true"
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "*").split(",")

# ---------------- Stripe Keys ---------------- #
STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY", "")
STRIPE_PUBLISHABLE_KEY = os.getenv("STRIPE_PUBLISHABLE_KEY", "")

# ---------------- Installed Apps ---------------- #
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Your custom apps
    'bookings',
    'chat',
    'dashboard',
    'help',
    'inventory',
    'maps',
    'payments',
    'projects',
    'reports',
    'reviews',
    'services',
    'settings',
    'support',
    'promotions',
    'vendors',
    'users',
    'website',

    # Third-party apps
    'rest_framework',
    'corsheaders',
    'django_extensions',
    'channels',
]

# ---------------- Middleware ---------------- #
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'nexplumb.urls'

# ---------------- Templates ---------------- #
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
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

# ---------------- WSGI / ASGI ---------------- #
WSGI_APPLICATION = 'nexplumb.wsgi.application'
ASGI_APPLICATION = 'nexplumb.asgi.application'

# ---------------- Channels (Redis) ---------------- #
CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {
            "hosts": [os.getenv("REDIS_URL", "redis://127.0.0.1:6379")],
        },
    },
}

# ---------------- Database ---------------- #
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# ---------------- Static & Media ---------------- #
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ---------------- Auth ---------------- #
AUTH_USER_MODEL = 'users.User'
LOGIN_REDIRECT_URL = '/dashboard/'
LOGOUT_REDIRECT_URL = '/home'
LOGIN_URL = 'users:login'

# ---------------- Email (Gmail SMTP setup) ---------------- #
# EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = "muhammadshaheryar1920@gmail.com"  # ✅ Your Gmail
EMAIL_HOST_PASSWORD = "vikw kwmp vcav igas"  # ⚠️ Paste Gmail App Password
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER

# ---------------- Defaults ---------------- #
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ---------------- CORS ---------------- #
CORS_ALLOW_ALL_ORIGINS = DEBUG
CORS_ALLOWED_ORIGINS = os.getenv("CORS_ALLOWED_ORIGINS", "").split(",") if not DEBUG else []

# ---------------- REST Framework ---------------- #
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
    ],
}

# ---------------- Sessions ---------------- #
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_AGE = 1209600  # 2 weeks

# ---------------- Security (Production) ---------------- #
if not DEBUG:
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = 'DENY'

# ---------------- MongoDB Initialization ---------------- #
try:
    from nexplumb.mongodb import init_mongo
    mongo_db = init_mongo()
except Exception as e:
    print("⚠️ Mongo init error:", e)
    mongo_db = None

# Make mongo_db accessible across Django
import sys
sys.modules[__name__].mongo_db = mongo_db