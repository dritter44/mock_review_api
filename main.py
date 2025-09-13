#!/usr/bin/env python3
"""
Django Mock Reviews API Server - Main Entry Point
Run with: python main.py
"""

import os
import sys
import django
from django.conf import settings
from django.core.management import execute_from_command_line
from django.urls import path, include
from django.core.wsgi import get_wsgi_application

# Add current directory to Python path to enable imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import API modules
from review_apis.gmb_api import gmb_urlpatterns
from review_apis.facebook_api import facebook_urlpatterns
from review_apis.yelp_api import yelp_urlpatterns

# Configure Django settings
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='mock-reviews-secret-key-for-development-only',
        ROOT_URLCONF=__name__,
        ALLOWED_HOSTS=['*'],
        MIDDLEWARE=[
            'django.middleware.security.SecurityMiddleware',
            'django.middleware.common.CommonMiddleware',
        ],
        USE_TZ=True,
    )

django.setup()

# Combine all URL patterns
urlpatterns = gmb_urlpatterns + facebook_urlpatterns + yelp_urlpatterns

# WSGI application
application = get_wsgi_application()

if __name__ == '__main__':
    # Run the development server
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
        sys.argv.append('8000')
    
    execute_from_command_line(sys.argv)