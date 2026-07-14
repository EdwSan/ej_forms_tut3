import os
from pathlib import Path
from .base import *

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent.parent

print("Base Dir Local:", BASE_DIR)

# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.1/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-xt7kc5+so07v(@l!5iq71un3jjt(u+iiwowklx6hw#p#vg0l6z'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# Application definition
# This is for Google App Engine
# ALLOWED_HOSTS = ['mi-proyecto-one.rj.r.appspot.com', 'mi-proyecto-one.uc.r.appspot.com', 'localhost', '127.0.0.1']
# ALLOWED_HOSTS = ['*']
# ALLOWED_HOSTS = ['.appspot.com', 'localhost', '127.0.0.1']


# Database
# https://docs.djangoproject.com/en/5.1/ref/settings/#databases

# Configuracion para SqlLite Local
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.sqlite3',
#         'NAME': BASE_DIR / 'db.sqlite3',
#     }
# }

# Configuracion para Postgree Local
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'Biblioteca',
        'USER': 'postgres',
        'PASSWORD': 'cOLOMBIANA*2025',
        'HOST': '127.0.0.1',
        'DATABASE_PORT': '5435',
    }
}

# Configuracion para MySql Local
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.mysql',
#         'NAME': 'Biblioteca',
#         'USER': 'root',
#         'PASSWORD': 'Colombiana12',
#         'HOST': 'localhost',  # o la IP del servidor MySQL
#         'PORT': '3306',       # puerto por defecto de MySQL
#     }
# } 

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.1/howto/static-files/

STATIC_URL = '/static/'
STATICROOT = BASE_DIR / 'static'

STATICFILES_DIRS = [
    BASE_DIR / "static",
]

#Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
