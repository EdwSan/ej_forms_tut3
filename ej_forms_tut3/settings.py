from pathlib import Path
from django.contrib.messages import constants as messages
from django.conf import settings
from django.conf.urls.static import static  
from dotenv  import load_dotenv
import os
import dj_database_url


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from .env file
load_dotenv()

print("BASE_DIR PRODUCCION:", BASE_DIR)

SECRET_KEY = os.getenv('SECRET_KEY')

print("SECRET_KEY:", SECRET_KEY)

# SECURITY WARNING: don't run with debug turned on in production!
# DEBUG desde entorno (False por defecto en producción)
DEBUG = True

# This is for Google App Engine
# ALLOWED_HOSTS = ['formasempleadosdjango001.alwaysdata.net', 'localhost', '127.0.0.1']
# ALLOWED_HOSTS = ['EdwardSanchez.pythonanywhere.com']
# ALLOWED_HOSTS desde entorno (comas separan hostnames)
# ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

ALLOWED_HOSTS = [ 'localhost', '127.0.0.1', 'web-production-19e87c28.up.railway.app']

# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django_filters',
    'whitenoise.runserver_nostatic',
    'autenticacion.apps.AutenticacionConfig',
    'autores.apps.AutoresConfig',
    'empleados.apps.EmpleadosConfig',
    'crispy_forms',
    "crispy_bootstrap5",
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'ej_forms_tut3.urls'

CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"

AUTHENTICATION_BACKENDS = [
    'autenticacion.backends.EmailOrUsernameModelBackend'
]

LOGIN_REDIRECT_URL = 'home'
LOGIN_URL = 'login'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': ['template'],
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

WSGI_APPLICATION = 'ej_forms_tut3.wsgi.application'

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
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql_psycopg2',
#         'NAME': 'Biblioteca',
#         'USER': 'postgres',
#         'PASSWORD': 'cOLOMBIANA*2025',
#         'HOST': '127.0.0.1',
#         'DATABASE_PORT': '5435',
#     }
# }

# Configuracion para MySql Local
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.mysql',
#         'NAME': 'Biblioteca',
#         'USER': 'admin',
#         'PASSWORD': 'tu_contraseña',
#         'HOST': 'localhost',  # o la IP del servidor MySQL
#         'PORT': '3306',       # puerto por defecto de MySQL
#     }
# } 

# Configuracion para Postgree en Servidor Alwaysdata
#DATABASES = {
#    'default': {
#        'ENGINE': 'django.db.backends.postgresql_psycopg2',
#        'NAME': 'freepages_gestionpedidos',
#        'USER': 'freepages',
#        'PASSWORD': 'Bogota*3971',
#        'HOST': 'postgresql-freepages.alwaysdata.net',
#        'DATABASE_PORT': '5432',
#    }
#}

DATABASES = {
    'default': dj_database_url.config(default=os.getenv('DATABASE_URL'))
}


# Password validation
# https://docs.djangoproject.com/en/5.1/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.1/topics/i18n/


LANGUAGE_CODE =  'es-CO'
TIME_ZONE = 'America/Bogota'
USE_I18N = True 
USE_TZ = True
DECIMAL_SEPARATOR = '.'
DATE_FORMAT = ['%Y/%m/%d', '%Y-%m-%d']
DATE_INPUT_FORMATS = ['%Y/%m/%d', '%Y-%m-%d']


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.1/howto/static-files/


#STATIC_URL = '/static/'
#STATICROOT = BASE_DIR / 'static'
#STATICFILES_DIRS = [
#    BASE_DIR / "static",
#]


# En produccion
# STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles') # For production
# STATICFILES_DIRS = [
#       os.path.join(BASE_DIR, 'static'), # For development
# ]


# Static files: en PRODUCCION use STATIC_ROOT y WhiteNoise o nginx
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')  # destino para collectstatic
print("STATIC_ROOT:", STATIC_ROOT)

STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]
    
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Email
# https://docs.djangoproject.com/en/6.1/topics/email/#topic-email-configuration

MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.console.EmailBackend',
    },
}

#Media files
if DEBUG:
    MEDIA_URL = '/media/'
    MEDIA_ROOT = BASE_DIR / 'media'
else:
    # Media files IN PRODUCTION
    MEDIA_URL = '/media/'
    MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

CSRF_TRUSTED_ORIGINS = [
    'http://*',
    'https://web-production-19e87c28.up.railway.app',
]


# MESSAGE_TAGS = {
#     messages.ERROR:"danger"
# }

# Default primary key field type
# https://docs.djangoproject.com/en/5.1/ref/settings/#default-auto-field

#DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'