"""
Test configuration and runner for Facebook API tests
"""

import os
import sys
import django
from django.conf import settings

def setup_django():
    """Configure Django settings for testing"""
    if not settings.configured:
        settings.configure(
            DEBUG=True,
            DATABASES={
                'default': {
                    'ENGINE': 'django.db.backends.sqlite3',
                    'NAME': ':memory:',
                }
            },
            INSTALLED_APPS=[
                'django.contrib.contenttypes',
                'django.contrib.auth',
            ],
            USE_TZ=True,
            SECRET_KEY='test-secret-key-for-testing-only',
        )
        django.setup()

def run_tests():
    """Run all Facebook API tests"""
    setup_django()
    
    # Add the project root to Python path
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
    
    # Import and run tests
    import unittest
    from tests.test_facebook_api import (
        TestFacebookGraphRatings,
        TestListFacebookPages,
        TestFacebookPageInfo,
        TestFacebookURLPatterns,
        TestFacebookAPIIntegration
    )
    
    # Create test suite
    test_suite = unittest.TestSuite()
    
    # Add test cases
    test_classes = [
        TestFacebookGraphRatings,
        TestListFacebookPages,
        TestFacebookPageInfo,
        TestFacebookURLPatterns,
        TestFacebookAPIIntegration
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        test_suite.addTests(tests)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
