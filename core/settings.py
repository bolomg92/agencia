from pathlib import Path

import os 
import environ

# definir variables de environ

env = environ.Env() # esto es lo que se usa cuando se usan variables de ambiente complicadas como listas
environ.Env.read_env() # función que activa environ y lee archivo .env


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent # apunta a la carpeta base del proyecto que es la carpeta de todo el proyecto: la carpeta Agencia


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.1/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!

# en esta parte tenemos que proteger la variable secreta se tiene que modificar la línea de código, 
# la línea original era: SECRET_KEY = 'django-insecure-gvf4x(w-6!k!u)8-^5jtz0ds7*y-_sq63*1c1d%2$o&mo7%h4z'
# se tiene que borrar y ponerlo en el archivo .env pero solamente lo que viene despues del django-insecure-
# se pasaría así: SECRET_KEY = 'gvf4x(w-6!k!u)8-^5jtz0ds7*y-_sq63*1c1d%2$o&mo7%h4z'

SECRET_KEY = os.environ.get('SECRET_KEY') #os permite acceder a la carpeta y buscar en el archivo .env la variable SECRET_KEY

# SECURITY WARNING: don't run with debug turned on in production!

# DEBUG también se quiere proteger, lo hacemos de la misma manera
# La línea original es DEBUG=TRUE

DEBUG = os.environ.get('DEBUG')

# ALLOWED_HOSTS Permite el accedo del dominoo al backend, para que no cualquiera pueda acceder
# la línea original es: ALLOWED_HOSTS = [] 
# se puede poner así ALLOWED_HOSTS = ['*','murkiva.com','www-murkiva.com'] 
# el asterisco: '*' indica que cualquiera puede entrar, es una mala práctica

ALLOWED_HOSTS = env.list['ALLOWED_HOSTS_DEV'] # se pone dev porque es verisión developer y se agrega a archivo .env

# Application definition
# En esta parte definimos las aplicaciones, por ejemplo un blog


INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

# Contiene las apps del proyecto
PROYECT_APPS[

]


# se trae algunas de las librerías del proyecto
THIRD_PARTY_APPS = [ 
    'corsheaders',
    'rest_framework',
    'ckeditor'.
    'ckeditor_uploader'
]


# se combinan las tres listas anteriores
INSTALLED_APPS1 = INSTALLED_APPS + PROYECT_APPS + THIRD_PARTY_APPSIRD_PARTY_APPS

# esta configuración de ckeditor se extrae de su documentación en pypy
CKEDITOR_CONFIGS = {
    'default': {
        'toolbar': 'Custom',
        'toolbar_Custom': [
            ['Bold', 'Italic', 'Underline'],
            ['NumberedList', 'BulletedList', '-', 'Outdent', 'Indent', '-', 'JustifyLeft', 'JustifyCenter', 'JustifyRight', 'JustifyBlock'],
            ['Link', 'Unlink'],
            ['RemoveFormat', 'Source']
        ],
        'autoParagraph': False
    }
}

# indica que los archivos multimedia se van a poner en la carpeta media
CKEDITOR_UPLOAD_PATH = "/media/"


# agregar la línea: corsheaders.middleware.CorsMiddleware, tiene que estar hasta arriba
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'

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

WSGI_APPLICATION = 'core.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.1/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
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

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.1/howto/static-files/

STATIC_URL = 'static/'

# Default primary key field type
# https://docs.djangoproject.com/en/5.1/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# Se agrega esta línea para indicar que cuando no se este en modo debug se usa lo indicado
# en deploy
if not DEBUG:
    ALLOWED_HOSTS = env.list['ALLOWED_HOSTS_DEPLOY'] 
