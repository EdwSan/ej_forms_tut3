from tkinter import FALSE

from .base import *

import os
from pathlib import Path
import dj_database_url
from dotenv  import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = os.environ.get('DJANGO_BASE_DIR', Path(__file__).resolve().parent.parent)

print("BASE_DIR PRODUCCION:", BASE_DIR)

# SECURITY WARNING: keep the secret key used in production secret!
# Get secret key from environment variable for production
#SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')


SECRET_KEY = os.getenv('SECRET_KEY')

print("SECRET_KEY:", SECRET_KEY)

# SECURITY WARNING: don't run with debug turned on in production!
# DEBUG desde entorno (False por defecto en producción)
DEBUG = False

# This is for Google App Engine
# ALLOWED_HOSTS = ['formasempleadosdjango001.alwaysdata.net', 'localhost', '127.0.0.1']
# ALLOWED_HOSTS = ['EdwardSanchez.pythonanywhere.com']
# ALLOWED_HOSTS desde entorno (comas separan hostnames)
# ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

ALLOWED_HOSTS = [ 'localhost', '127.0.0.1', 'web-production-19e87c28.up.railway.app']

    
# Database
# https://docs.djangoproject.com/en/5.1/ref/settings/#databases


# DATABASES: usar DATABASE_URL si está (ej. postgres://user:pass@host:port/dbname)
# DATABASES = {
#     'default': dj_database_url.config(
#         default=os.environ.get('DATABASE_URL',
#             'postgresql://formasempleadosdjango001:Bogota*3971@postgresql-formasempleadosdjango001.alwaysdata.net:5432/formasempleadosdjango001_biblioteca'
#         ),
#         conn_max_age=600,
#         ssl_require= os.environ.get('DATABASE_SSL_REQUIRE','True') == 'True'
#     )
# }

# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql',
#         'NAME': os.environ.get('DATABASE_NAME'),
#         'USER': os.environ.get('DATABASE_USER'),
#         'PASSWORD': os.environ.get('DATABASE_PASSWORD'),
#         'HOST': os.environ.get('DATABASE_HOST'),
#         'PORT': os.environ.get('DATABASE_PORT'),
#         'CONN_MAX_AGE': 60,  # Mantiene abierta la conexión 60 segundos para mejorar rendimiento
#         'OPTIONS': {
#             'sslmode': 'require' if os.environ.get('DATABASE_SSL_REQUIRE', 'True') == 'True' else 'prefer',
#         },
#     } 
# }

DATABASES = {
    'default': dj_database_url.config(default=os.getenv('DATABASE_URL'))
}


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.1/howto/static-files/


# En produccion
#STATIC_ROOT = os.path.join(BASE_DIR, 'static/') # For production
# STATICFILES_DIRS = [
#        os.path.join(BASE_DIR, 'static'), # For development
#  ]

# Static files: en PRODUCCION use STATIC_ROOT y WhiteNoise o nginx
STATIC_URL = '/static/'

STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')  # destino para collectstatic

print("STATIC_ROOT:", STATIC_ROOT)


# Incluir STATICFILES_DIRS solo en modo debug para evitar solapamiento con STATIC_ROOT
if DEBUG:
    STATICFILES_DIRS = [
        os.path.join(BASE_DIR, 'static'),  # carpeta de desarrollo
    ]
else:
    STATICFILES_DIRS = []
    
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Media files IN PRODUCTION
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')


CSRF_TRUSTED_ORIGINS = ['http://*','web-production-19e87c28.up.railway.app']

# ADICIONADO POR COPILOT

# Seguridad HTTPS y cookies seguras (activar cuando uses HTTPS) 
#SECURE_SSL_REDIRECT = os.environ.get('DJANGO_SECURE_SSL_REDIRECT', 'True') == 'True'
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
#SECURE_HSTS_SECONDS = int(os.environ.get('DJANGO_SECURE_HSTS_SECONDS', '31536000'))  # 1 año
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = 'DENY'

# Si tu proxy (ej. nginx) termina TLS, permitir cabecera
#SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# CSRF trusted origins (añadir https://tu-dominio)
# CSRF_TRUSTED_ORIGINS = os.environ.get('DJANGO_CSRF_TRUSTED_ORIGINS', '').split(',')

# CSRF trusted origins (añadir https://tu-dominio)
# _raw_csrf_origins = os.environ.get('DJANGO_CSRF_TRUSTED_ORIGINS', '')
# CSRF_TRUSTED_ORIGINS = []
# if _raw_csrf_origins:
#     # split, strip, descartar vacíos, y asegurar scheme (por defecto https://)
#     CSRF_TRUSTED_ORIGINS = [
#         origin.strip() if origin.strip().startswith(('http://', 'https://'))
#         else 'https://' + origin.strip()
#         for origin in _raw_csrf_origins.split(',')
#         if origin.strip()
#     ]

# Logging básico para producción
# LOGGING = {
#     'version': 1,
#     'disable_existing_loggers': False,
#     'handlers': {
#         'console': {'class': 'logging.StreamHandler'},
#     },
#     'root': {
#         'handlers': ['console'],
#         'level': os.environ.get('DJANGO_LOG_LEVEL', 'WARNING'),
#     },
# }
