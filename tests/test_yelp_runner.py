"""
Test runner for Yelp Data Creator tests
"""

import os
import sys

def run_yelp_tests():
    """Run all Yelp Data Creator tests"""
    # Add the project root to Python path
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
    
    # Import and run tests
    import unittest
    from tests.test_yelp_data_creator import (
        TestYelpDataConstants,
        TestUtilityFunctions,
        TestBusinessResponseGeneration,
        TestYelpReviewsGeneration,
        TestYelpResponseFunctions,
        TestCachingFunctions,
        TestErrorHandling,
        TestYelpDataIntegration
    )
    
    # Create test suite
    test_suite = unittest.TestSuite()
    
    # Add test cases
    test_classes = [
        TestYelpDataConstants,
        TestUtilityFunctions,
        TestBusinessResponseGeneration,
        TestYelpReviewsGeneration,
        TestYelpResponseFunctions,
        TestCachingFunctions,
        TestErrorHandling,
        TestYelpDataIntegration
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        test_suite.addTests(tests)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_yelp_tests()
    sys.exit(0 if success else 1)
