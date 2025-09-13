"""
Unit tests for Facebook API endpoints
Tests the Facebook Graph API mock endpoints functionality
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
from django.test import TestCase, RequestFactory
from django.http import JsonResponse, Http404
import json

# Import the functions to test
from review_apis.facebook_api import (
    facebook_graph_ratings,
    list_facebook_pages,
    facebook_page_info,
    facebook_urlpatterns
)


class TestFacebookGraphRatings(TestCase):
    """Test cases for facebook_graph_ratings endpoint"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.factory = RequestFactory()
        self.valid_page_id = 'page123'
        self.invalid_page_id = 'nonexistent_page'
    
    @patch('review_apis.facebook_api.create_cached_facebook_response')
    def test_valid_page_id_success(self, mock_create_response):
        """Test successful response for valid page ID"""
        # Mock the response data
        mock_response_data = {
            "data": [
                {
                    "id": "review1",
                    "rating": 5,
                    "review_text": "Great place!",
                    "created_time": "2024-01-01T10:00:00+0000"
                }
            ],
            "paging": {
                "cursors": {
                    "before": "cursor_before",
                    "after": "cursor_after"
                }
            }
        }
        mock_create_response.return_value = mock_response_data
        
        # Create request
        request = self.factory.get(f'/graph/v19.0/{self.valid_page_id}/ratings')
        
        # Call the function
        response = facebook_graph_ratings(request, self.valid_page_id)
        
        # Assertions
        self.assertIsInstance(response, JsonResponse)
        self.assertEqual(response.status_code, 200)
        
        # Verify the mock was called with correct parameters
        mock_create_response.assert_called_once_with(
            self.valid_page_id, 
            limit=25, 
            after=''
        )
    
    def test_invalid_page_id_404(self):
        """Test 404 error for invalid page ID"""
        request = self.factory.get(f'/graph/v19.0/{self.invalid_page_id}/ratings')
        
        with self.assertRaises(Http404):
            facebook_graph_ratings(request, self.invalid_page_id)
    
    @patch('review_apis.facebook_api.create_cached_facebook_response')
    def test_valid_limit_parameter(self, mock_create_response):
        """Test with valid limit parameter"""
        mock_response_data = {"data": []}
        mock_create_response.return_value = mock_response_data
        
        request = self.factory.get(f'/graph/v19.0/{self.valid_page_id}/ratings?limit=50')
        response = facebook_graph_ratings(request, self.valid_page_id)
        
        self.assertEqual(response.status_code, 200)
        mock_create_response.assert_called_once_with(
            self.valid_page_id, 
            limit=50, 
            after=''
        )
    
    def test_invalid_limit_too_low(self):
        """Test error for limit parameter too low"""
        request = self.factory.get(f'/graph/v19.0/{self.valid_page_id}/ratings?limit=0')
        response = facebook_graph_ratings(request, self.valid_page_id)
        
        self.assertEqual(response.status_code, 400)
        response_data = json.loads(response.content)
        self.assertEqual(response_data["error"], "Invalid limit")
        self.assertIn("between 1 and 100", response_data["message"])
    
    def test_invalid_limit_too_high(self):
        """Test error for limit parameter too high"""
        request = self.factory.get(f'/graph/v19.0/{self.valid_page_id}/ratings?limit=101')
        response = facebook_graph_ratings(request, self.valid_page_id)
        
        self.assertEqual(response.status_code, 400)
        response_data = json.loads(response.content)
        self.assertEqual(response_data["error"], "Invalid limit")
        self.assertIn("between 1 and 100", response_data["message"])
    
    def test_invalid_limit_non_integer(self):
        """Test error for non-integer limit parameter"""
        request = self.factory.get(f'/graph/v19.0/{self.valid_page_id}/ratings?limit=abc')
        response = facebook_graph_ratings(request, self.valid_page_id)
        
        self.assertEqual(response.status_code, 400)
        response_data = json.loads(response.content)
        self.assertEqual(response_data["error"], "Invalid parameter")
        self.assertIn("valid integer", response_data["message"])
    
    @patch('review_apis.facebook_api.create_cached_facebook_response')
    def test_after_pagination_parameter(self, mock_create_response):
        """Test with after pagination parameter"""
        mock_response_data = {"data": []}
        mock_create_response.return_value = mock_response_data
        
        request = self.factory.get(f'/graph/v19.0/{self.valid_page_id}/ratings?after=cursor123')
        response = facebook_graph_ratings(request, self.valid_page_id)
        
        self.assertEqual(response.status_code, 200)
        mock_create_response.assert_called_once_with(
            self.valid_page_id, 
            limit=25, 
            after='cursor123'
        )
    
    @patch('review_apis.facebook_api.create_cached_facebook_response')
    def test_data_generation_error(self, mock_create_response):
        """Test handling of data generation errors"""
        mock_create_response.side_effect = Exception("Database connection failed")
        
        request = self.factory.get(f'/graph/v19.0/{self.valid_page_id}/ratings')
        response = facebook_graph_ratings(request, self.valid_page_id)
        
        self.assertEqual(response.status_code, 500)
        response_data = json.loads(response.content)
        self.assertEqual(response_data["error"], "Unable to retrieve ratings")
        self.assertEqual(response_data["message"], "Database connection failed")


class TestListFacebookPages(TestCase):
    """Test cases for list_facebook_pages endpoint"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.factory = RequestFactory()
    
    @patch('review_apis.facebook_api.FACEBOOK_PAGES')
    def test_list_pages_success(self, mock_facebook_pages):
        """Test successful listing of Facebook pages"""
        mock_facebook_pages = {
            'page123': {
                'business_id': '67890',
                'name': 'Sweet Dreams Bakery'
            },
            'page456': {
                'business_id': '67891',
                'name': 'Bella Vista Italian'
            }
        }
        
        with patch('review_apis.facebook_api.FACEBOOK_PAGES', mock_facebook_pages):
            request = self.factory.get('/facebook/pages/')
            response = list_facebook_pages(request)
            
            self.assertIsInstance(response, JsonResponse)
            self.assertEqual(response.status_code, 200)
            
            response_data = json.loads(response.content)
            self.assertEqual(response_data["total_pages"], 2)
            self.assertIn("pages", response_data)
            
            pages = response_data["pages"]
            self.assertIn("page123", pages)
            self.assertIn("page456", pages)
            self.assertEqual(pages["page123"]["name"], "Sweet Dreams Bakery")
            self.assertEqual(pages["page123"]["business_id"], "67890")
    
    @patch('review_apis.facebook_api.FACEBOOK_PAGES')
    def test_empty_pages_list(self, mock_facebook_pages):
        """Test response when no pages are available"""
        mock_facebook_pages = {}
        
        with patch('review_apis.facebook_api.FACEBOOK_PAGES', mock_facebook_pages):
            request = self.factory.get('/facebook/pages/')
            response = list_facebook_pages(request)
            
            self.assertEqual(response.status_code, 200)
            response_data = json.loads(response.content)
            self.assertEqual(response_data["total_pages"], 0)
            self.assertEqual(len(response_data["pages"]), 0)


class TestFacebookPageInfo(TestCase):
    """Test cases for facebook_page_info endpoint"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.factory = RequestFactory()
        self.valid_page_id = 'page123'
        self.invalid_page_id = 'nonexistent_page'
    
    @patch('review_apis.facebook_api.FACEBOOK_PAGES')
    def test_valid_page_info_success(self, mock_facebook_pages):
        """Test successful retrieval of page info"""
        mock_page_data = {
            'business_id': '67890',
            'name': 'Sweet Dreams Bakery'
        }
        mock_facebook_pages = {self.valid_page_id: mock_page_data}
        
        with patch('review_apis.facebook_api.FACEBOOK_PAGES', mock_facebook_pages):
            request = self.factory.get(f'/facebook/pages/{self.valid_page_id}/')
            response = facebook_page_info(request, self.valid_page_id)
            
            self.assertIsInstance(response, JsonResponse)
            self.assertEqual(response.status_code, 200)
            
            response_data = json.loads(response.content)
            self.assertEqual(response_data["id"], self.valid_page_id)
            self.assertEqual(response_data["name"], "Sweet Dreams Bakery")
            self.assertEqual(response_data["business_id"], "67890")
    
    def test_invalid_page_info_404(self):
        """Test 404 error for invalid page ID in page info"""
        request = self.factory.get(f'/facebook/pages/{self.invalid_page_id}/')
        
        with self.assertRaises(Http404):
            facebook_page_info(request, self.invalid_page_id)


class TestFacebookURLPatterns(TestCase):
    """Test cases for URL patterns configuration"""
    
    def test_url_patterns_structure(self):
        """Test that URL patterns are properly configured"""
        self.assertIsInstance(facebook_urlpatterns, list)
        self.assertEqual(len(facebook_urlpatterns), 3)
        
        # Check that all expected patterns are present by converting to strings
        pattern_paths = [str(pattern.pattern) for pattern in facebook_urlpatterns]
        self.assertIn('graph/v19.0/<str:page_id>/ratings', pattern_paths)
        self.assertIn('facebook/pages/', pattern_paths)
        self.assertIn('facebook/pages/<str:page_id>/', pattern_paths)
    
    def test_url_pattern_names(self):
        """Test that URL patterns have correct names"""
        pattern_names = [pattern.name for pattern in facebook_urlpatterns]
        self.assertIn('facebook_graph_ratings', pattern_names)
        self.assertIn('list_facebook_pages', pattern_names)
        self.assertIn('facebook_page_info', pattern_names)


class TestFacebookAPIIntegration(TestCase):
    """Integration tests for Facebook API"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.factory = RequestFactory()
    
    @patch('review_apis.facebook_api.create_cached_facebook_response')
    def test_full_request_flow(self, mock_create_response):
        """Test complete request flow with realistic data"""
        # Mock realistic response data
        mock_response_data = {
            "data": [
                {
                    "id": "review_123",
                    "rating": 5,
                    "review_text": "Amazing service and great food!",
                    "created_time": "2024-01-15T14:30:00+0000",
                    "reviewer": {
                        "id": "user_456",
                        "name": "John Doe"
                    }
                },
                {
                    "id": "review_124", 
                    "rating": 4,
                    "review_text": "Good experience overall",
                    "created_time": "2024-01-14T09:15:00+0000",
                    "reviewer": {
                        "id": "user_789",
                        "name": "Jane Smith"
                    }
                }
            ],
            "paging": {
                "cursors": {
                    "before": "cursor_before_123",
                    "after": "cursor_after_456"
                },
                "next": "https://graph.facebook.com/v19.0/page123/ratings?after=cursor_after_456"
            }
        }
        mock_create_response.return_value = mock_response_data
        
        # Test the complete flow
        request = self.factory.get('/graph/v19.0/page123/ratings?limit=10&after=cursor_start')
        response = facebook_graph_ratings(request, 'page123')
        
        # Verify response
        self.assertEqual(response.status_code, 200)
        response_data = json.loads(response.content)
        self.assertIn("data", response_data)
        self.assertIn("paging", response_data)
        self.assertEqual(len(response_data["data"]), 2)
        
        # Verify mock was called correctly
        mock_create_response.assert_called_once_with(
            'page123',
            limit=10,
            after='cursor_start'
        )


if __name__ == '__main__':
    # Configure Django settings for testing
    import os
    import django
    from django.conf import settings
    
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
        )
        django.setup()
    
    # Run the tests
    unittest.main()
