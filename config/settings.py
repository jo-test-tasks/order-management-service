from pathlib import Path
from datetime import datetime

# =====================
# Base
# =====================

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "6x0*&)@#53!=b_^wdyoale@7fh18v)*!4v&+!-903)j9yf8r)c"

DEBUG = True

ALLOWED_HOSTS = ["*"]


# =====================
# Applications
# =====================

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    "rest_framework",
    "corsheaders",

    "bookings",
]


# =====================
# Middleware
# =====================

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# =====================
# URLs / WSGI
# =====================

ROOT_URLCONF = "config.urls"

WSGI_APPLICATION = "config.wsgi.application"


# =====================
# Templates
# =====================

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],  # если нет — можно удалить
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]


# =====================
# Database
# =====================

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# =====================
# Password validation
# =====================

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# =====================
# Internationalization
# =====================

LANGUAGE_CODE = "uk"

TIME_ZONE = "Europe/Kyiv"

USE_I18N = True
USE_TZ = False
USE_L10N = False

APPEND_SLASH = True


# =====================
# Static / Media
# =====================

STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "files" / "static"]
STATIC_ROOT = BASE_DIR / "files" / "static_prod"

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "files" / "media"


# =====================
# Default PK
# =====================

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# =====================
# Logging
# files/logs/server/YYYY/MM/DD.log
# =====================

now = datetime.now()

LOG_DIR = (
    BASE_DIR
    / "files"
    / "logs"
    / "server"
    / f"{now.year}"
    / f"{now.month:02d}"
)

LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / f"{now.day:02d}.log"

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "console": {
            "format": "LOG_%(levelname)-2s %(name)-15s: %(message)s"
        },
        "file": {
            "format": "%(asctime)s %(levelname)-2s %(name)s: %(message)s"
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "console",
        },
        "file": {
            "class": "logging.FileHandler",
            "level": "DEBUG",
            "formatter": "file",
            "filename": str(LOG_FILE),
        },
    },
    "loggers": {
        "": {
            "handlers": ["console", "file"],
            "level": "INFO",
        },
    },
}

REST_FRAMEWORK = {
    "EXCEPTION_HANDLER": "config.interfaces.http.exceptions.custom_exception_handler",
}
