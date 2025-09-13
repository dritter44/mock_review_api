"""
Unit tests for Yelp Data Creator
Tests the Yelp API mock data generation functionality
"""

import unittest
from unittest.mock import patch, MagicMock
import json
from datetime import datetime, timedelta
import random

# Import the functions to test
from data_factory.yelp_data.yelp_data_creator import (
    YELP_BUSINESSES,
    BAKERY_REVIEWS,
    ITALIAN_REVIEWS,
    COFFEE_REVIEWS,
    generate_yelp_image_url,
    generate_review_id,
    generate_business_response,
    generate_yelp_reviews,
    get_yelp_reviews_for_business,
    create_yelp_response,
    get_cached_yelp_reviews,
    create_cached_yelp_response
)


class TestYelpDataConstants(unittest.TestCase):
    """Test cases for data constants and mappings"""
    
    def test_yelp_businesses_structure(self):
        """Test that YELP_BUSINESSES has correct structure"""
        self.assertIsInstance(YELP_BUSINESSES, dict)
        self.assertGreater(len(YELP_BUSINESSES), 0)
        
        # Test each business has required fields
        for business_id, info in YELP_BUSINESSES.items():
            self.assertIsInstance(business_id, str)
            self.assertIn('business_id', info)
            self.assertIn('name', info)
            self.assertIsInstance(info['business_id'], str)
            self.assertIsInstance(info['name'], str)
    
    def test_yelp_businesses_content(self):
        """Test specific business content"""
        self.assertIn('sweet-dreams-bakery-chicago', YELP_BUSINESSES)
        self.assertIn('bella-vista-italian-chicago', YELP_BUSINESSES)
        self.assertIn('brew-bean-coffee-chicago', YELP_BUSINESSES)
        
        bakery = YELP_BUSINESSES['sweet-dreams-bakery-chicago']
        self.assertEqual(bakery['name'], 'Sweet Dreams Bakery')
        self.assertEqual(bakery['business_id'], '67890')
    
    def test_review_templates_structure(self):
        """Test that review templates have correct structure"""
        for review_template in [BAKERY_REVIEWS, ITALIAN_REVIEWS, COFFEE_REVIEWS]:
            self.assertIsInstance(review_template, list)
            self.assertGreater(len(review_template), 0)
            
            for review in review_template:
                self.assertIn('rating', review)
                self.assertIn('text', review)
                self.assertIn('user_name', review)
                self.assertIn('days_ago', review)
                
                # Validate rating range
                self.assertGreaterEqual(review['rating'], 1)
                self.assertLessEqual(review['rating'], 5)
                
                # Validate days_ago
                self.assertGreaterEqual(review['days_ago'], 0)


class TestUtilityFunctions(unittest.TestCase):
    """Test cases for utility functions"""
    
    def test_generate_yelp_image_url(self):
        """Test Yelp image URL generation"""
        url = generate_yelp_image_url()
        
        # Test URL format
        self.assertIsInstance(url, str)
        self.assertTrue(url.startswith('https://s3-media'))
        self.assertTrue(url.endswith('.jpg'))
        self.assertIn('fl.yelpcdn.com/photo/', url)
        
        # Test URL contains hash-like string (more flexible length check)
        parts = url.split('/')
        photo_part = parts[-1].replace('.jpg', '')
        self.assertGreater(len(photo_part), 0)  # Should have some content
        
        # Test multiple calls generate different URLs
        urls = [generate_yelp_image_url() for _ in range(5)]
        self.assertEqual(len(set(urls)), 5)  # All should be unique
    
    def test_generate_review_id(self):
        """Test review ID generation"""
        review_id = generate_review_id()
        
        # Test ID format
        self.assertIsInstance(review_id, str)
        self.assertEqual(len(review_id), 22)
        
        # Test ID contains valid characters
        valid_chars = set('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_')
        self.assertTrue(all(c in valid_chars for c in review_id))
        
        # Test multiple calls generate different IDs
        ids = [generate_review_id() for _ in range(5)]
        self.assertEqual(len(set(ids)), 5)  # All should be unique


class TestBusinessResponseGeneration(unittest.TestCase):
    """Test cases for business response generation"""
    
    @patch('data_factory.yelp_data.yelp_data_creator.random.random')
    @patch('data_factory.yelp_data.yelp_data_creator.random.choice')
    def test_generate_business_response_high_rating(self, mock_choice, mock_random):
        """Test business response generation for high ratings"""
        mock_random.return_value = 0.5  # Will generate response (> 0.4)
        mock_choice.return_value = "Thank you for the wonderful review!"
        
        response = generate_business_response(5, "Test Business")
        
        self.assertIsNotNone(response)
        self.assertIn('text', response)
        self.assertIn('time_created', response)
        self.assertIn('business_user', response)
        
        business_user = response['business_user']
        self.assertIn('name', business_user)
        self.assertIn('role', business_user)
        self.assertIn('photo_url', business_user)
        
        # Test role is valid
        valid_roles = ['OWNER', 'MANAGER', 'CUSTOMER_SERVICE']
        self.assertIn(business_user['role'], valid_roles)
        
        # Verify mock was called
        mock_random.assert_called_once()
        mock_choice.assert_called_once()
    
    @patch('data_factory.yelp_data.yelp_data_creator.random.random')
    def test_generate_business_response_no_response(self, mock_random):
        """Test business response generation when no response is generated"""
        mock_random.return_value = 0.3  # Will not generate response (< 0.4)
        
        response = generate_business_response(4, "Test Business")
        
        self.assertIsNone(response)
        mock_random.assert_called_once()
    
    def test_generate_business_response_low_rating(self):
        """Test business response generation for low ratings"""
        with patch('data_factory.yelp_data.yelp_data_creator.random.random') as mock_random:
            with patch('data_factory.yelp_data.yelp_data_creator.random.choice') as mock_choice:
                mock_random.return_value = 0.5  # Will generate response
                mock_choice.return_value = "Thank you for your feedback."
                
                response = generate_business_response(2, "Test Business")
                
                self.assertIsNotNone(response)
                self.assertIn('feedback', response['text'].lower())
    
    def test_generate_business_response_time_format(self):
        """Test business response time format"""
        with patch('data_factory.yelp_data.yelp_data_creator.random.random') as mock_random:
            with patch('data_factory.yelp_data.yelp_data_creator.random.choice') as mock_choice:
                mock_random.return_value = 0.5  # Will generate response
                mock_choice.return_value = "Test response"
                
                response = generate_business_response(4, "Test Business")
                
                if response is not None:  # Check if response was generated
                    time_created = response['time_created']
                    self.assertTrue(time_created.endswith('+00:00'))
                    
                    # Test that time is parseable
                    time_str = time_created.replace('+00:00', '')
                    parsed_time = datetime.fromisoformat(time_str)
                    self.assertIsInstance(parsed_time, datetime)
                else:
                    self.fail("Expected response to be generated with mock values")


class TestYelpReviewsGeneration(unittest.TestCase):
    """Test cases for Yelp reviews generation"""
    
    def test_generate_yelp_reviews_valid_business(self):
        """Test generating reviews for valid business"""
        reviews = generate_yelp_reviews('sweet-dreams-bakery-chicago')
        
        self.assertIsInstance(reviews, list)
        self.assertGreater(len(reviews), 0)
        self.assertLessEqual(len(reviews), 6)  # Max 6 reviews
        
        # Test review structure
        for review in reviews:
            self.assertIn('time_created', review)
            self.assertIn('id', review)
            self.assertIn('rating', review)
            self.assertIn('text', review)
            self.assertIn('url', review)
            self.assertIn('user', review)
            self.assertIn('public_response', review)
            
            # Test rating range
            self.assertGreaterEqual(review['rating'], 1)
            self.assertLessEqual(review['rating'], 5)
            
            # Test user structure
            user = review['user']
            self.assertIn('name', user)
            self.assertIn('image_url', user)
            
            # Test URL format
            self.assertTrue(review['url'].startswith('https://www.yelp.com/biz/'))
    
    def test_generate_yelp_reviews_invalid_business(self):
        """Test generating reviews for invalid business"""
        reviews = generate_yelp_reviews('nonexistent-business')
        
        self.assertEqual(reviews, [])
    
    def test_generate_yelp_reviews_business_type_mapping(self):
        """Test that different business types get appropriate reviews"""
        bakery_reviews = generate_yelp_reviews('sweet-dreams-bakery-chicago')
        italian_reviews = generate_yelp_reviews('bella-vista-italian-chicago')
        coffee_reviews = generate_yelp_reviews('brew-bean-coffee-chicago')
        
        # All should have reviews
        self.assertGreater(len(bakery_reviews), 0)
        self.assertGreater(len(italian_reviews), 0)
        self.assertGreater(len(coffee_reviews), 0)
        
        # Test that reviews contain business-specific content
        bakery_texts = [r['text'] for r in bakery_reviews]
        italian_texts = [r['text'] for r in italian_reviews]
        coffee_texts = [r['text'] for r in coffee_reviews]
        
        # Check for business-specific keywords
        bakery_keywords = ['pastry', 'bakery', 'cake', 'bread', 'croissant']
        italian_keywords = ['italian', 'pasta', 'pizza', 'wine', 'restaurant']
        coffee_keywords = ['coffee', 'espresso', 'barista', 'brew', 'cafe']
        
        # At least one review should contain relevant keywords
        self.assertTrue(any(keyword in ' '.join(bakery_texts).lower() for keyword in bakery_keywords))
        self.assertTrue(any(keyword in ' '.join(italian_texts).lower() for keyword in italian_keywords))
        self.assertTrue(any(keyword in ' '.join(coffee_texts).lower() for keyword in coffee_keywords))
    
    def test_generate_yelp_reviews_sorting(self):
        """Test that reviews are sorted by date (newest first)"""
        reviews = generate_yelp_reviews('sweet-dreams-bakery-chicago')
        
        if len(reviews) > 1:
            # Check that reviews are sorted by time_created (newest first)
            for i in range(len(reviews) - 1):
                current_time = datetime.strptime(reviews[i]['time_created'], '%Y-%m-%d %H:%M:%S')
                next_time = datetime.strptime(reviews[i + 1]['time_created'], '%Y-%m-%d %H:%M:%S')
                self.assertGreaterEqual(current_time, next_time)


class TestYelpResponseFunctions(unittest.TestCase):
    """Test cases for Yelp response functions"""
    
    def test_get_yelp_reviews_for_business(self):
        """Test getting reviews for business"""
        reviews = get_yelp_reviews_for_business('sweet-dreams-bakery-chicago')
        
        self.assertIsInstance(reviews, list)
        self.assertGreater(len(reviews), 0)
        
        # Should be same as generate_yelp_reviews
        expected_reviews = generate_yelp_reviews('sweet-dreams-bakery-chicago')
        self.assertEqual(len(reviews), len(expected_reviews))
    
    def test_create_yelp_response(self):
        """Test creating complete Yelp response"""
        response = create_yelp_response('sweet-dreams-bakery-chicago')
        
        self.assertIsInstance(response, dict)
        self.assertIn('reviews', response)
        
        reviews_data = response['reviews']
        self.assertIn('review', reviews_data)
        
        reviews = reviews_data['review']
        self.assertIsInstance(reviews, list)
        self.assertGreater(len(reviews), 0)
    
    def test_create_yelp_response_invalid_business(self):
        """Test creating response for invalid business"""
        response = create_yelp_response('nonexistent-business')
        
        self.assertIsInstance(response, dict)
        self.assertIn('reviews', response)
        
        reviews_data = response['reviews']
        self.assertIn('review', reviews_data)
        
        reviews = reviews_data['review']
        self.assertEqual(reviews, [])


class TestCachingFunctions(unittest.TestCase):
    """Test cases for caching functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        # Clear cache before each test
        from data_factory.yelp_data.yelp_data_creator import _cached_reviews
        _cached_reviews.clear()
    
    def test_get_cached_yelp_reviews_first_call(self):
        """Test getting cached reviews on first call"""
        reviews = get_cached_yelp_reviews('sweet-dreams-bakery-chicago')
        
        self.assertIsInstance(reviews, list)
        self.assertGreater(len(reviews), 0)
    
    def test_get_cached_yelp_reviews_caching(self):
        """Test that reviews are cached and consistent"""
        # First call
        reviews1 = get_cached_yelp_reviews('sweet-dreams-bakery-chicago')
        
        # Second call should return same data
        reviews2 = get_cached_yelp_reviews('sweet-dreams-bakery-chicago')
        
        self.assertEqual(len(reviews1), len(reviews2))
        
        # Check that review IDs are the same (indicating caching)
        ids1 = [r['id'] for r in reviews1]
        ids2 = [r['id'] for r in reviews2]
        self.assertEqual(ids1, ids2)
    
    def test_get_cached_yelp_reviews_different_businesses(self):
        """Test caching for different businesses"""
        bakery_reviews = get_cached_yelp_reviews('sweet-dreams-bakery-chicago')
        italian_reviews = get_cached_yelp_reviews('bella-vista-italian-chicago')
        
        self.assertNotEqual(len(bakery_reviews), 0)
        self.assertNotEqual(len(italian_reviews), 0)
        
        # Reviews should be different for different businesses
        bakery_ids = [r['id'] for r in bakery_reviews]
        italian_ids = [r['id'] for r in italian_reviews]
        self.assertNotEqual(bakery_ids, italian_ids)
    
    def test_create_cached_yelp_response(self):
        """Test creating cached Yelp response"""
        response = create_cached_yelp_response('sweet-dreams-bakery-chicago')
        
        self.assertIsInstance(response, dict)
        self.assertIn('reviews', response)
        
        reviews_data = response['reviews']
        self.assertIn('review', reviews_data)
        
        reviews = reviews_data['review']
        self.assertIsInstance(reviews, list)
        self.assertGreater(len(reviews), 0)
    
    def test_create_cached_yelp_response_consistency(self):
        """Test that cached responses are consistent"""
        response1 = create_cached_yelp_response('sweet-dreams-bakery-chicago')
        response2 = create_cached_yelp_response('sweet-dreams-bakery-chicago')
        
        # Should have same structure and same number of reviews
        self.assertEqual(len(response1['reviews']['review']), len(response2['reviews']['review']))
        
        # Review IDs should be the same (indicating caching)
        ids1 = [r['id'] for r in response1['reviews']['review']]
        ids2 = [r['id'] for r in response2['reviews']['review']]
        self.assertEqual(ids1, ids2)


class TestErrorHandling(unittest.TestCase):
    """Test cases for error handling and edge cases"""
    
    def test_generate_yelp_reviews_empty_business_id(self):
        """Test generating reviews with empty business ID"""
        reviews = generate_yelp_reviews('')
        
        self.assertEqual(reviews, [])
    
    def test_generate_yelp_reviews_none_business_id(self):
        """Test generating reviews with None business ID"""
        reviews = generate_yelp_reviews(None)
        
        self.assertEqual(reviews, [])
    
    def test_business_response_edge_ratings(self):
        """Test business response with edge case ratings"""
        with patch('data_factory.yelp_data.yelp_data_creator.random.random') as mock_random:
            with patch('data_factory.yelp_data.yelp_data_creator.random.choice') as mock_choice:
                mock_random.return_value = 0.5  # Will generate response
                mock_choice.return_value = "Test response"
                
                # Test rating 1 (minimum)
                response1 = generate_business_response(1, "Test Business")
                self.assertIsNotNone(response1)
                
                # Test rating 5 (maximum)
                response5 = generate_business_response(5, "Test Business")
                self.assertIsNotNone(response5)
    
    def test_review_generation_with_mock_random(self):
        """Test review generation with controlled random values"""
        with patch('data_factory.yelp_data.yelp_data_creator.random.randint', return_value=3):
            with patch('data_factory.yelp_data.yelp_data_creator.random.sample') as mock_sample:
                mock_sample.return_value = BAKERY_REVIEWS[:3]
                
                reviews = generate_yelp_reviews('sweet-dreams-bakery-chicago')
                
                self.assertEqual(len(reviews), 3)


class TestYelpDataIntegration(unittest.TestCase):
    """Integration tests for Yelp data generation"""
    
    def test_full_data_generation_flow(self):
        """Test complete data generation flow"""
        business_id = 'sweet-dreams-bakery-chicago'
        
        # Test the complete flow
        cached_response = create_cached_yelp_response(business_id)
        
        # Verify response structure
        self.assertIsInstance(cached_response, dict)
        self.assertIn('reviews', cached_response)
        
        reviews_data = cached_response['reviews']
        self.assertIn('review', reviews_data)
        
        reviews = reviews_data['review']
        self.assertIsInstance(reviews, list)
        self.assertGreater(len(reviews), 0)
        
        # Verify each review has all required fields
        for review in reviews:
            required_fields = ['time_created', 'id', 'rating', 'text', 'url', 'user', 'public_response']
            for field in required_fields:
                self.assertIn(field, review)
            
            # Verify user structure
            user = review['user']
            self.assertIn('name', user)
            self.assertIn('image_url', user)
            
            # Verify URL format
            self.assertTrue(review['url'].startswith('https://www.yelp.com/biz/'))
            self.assertIn(business_id, review['url'])
    
    def test_all_businesses_have_reviews(self):
        """Test that all businesses in YELP_BUSINESSES can generate reviews"""
        for business_id in YELP_BUSINESSES.keys():
            reviews = generate_yelp_reviews(business_id)
            self.assertGreater(len(reviews), 0, f"No reviews generated for {business_id}")
            
            # Test cached version too
            cached_reviews = get_cached_yelp_reviews(business_id)
            self.assertGreater(len(cached_reviews), 0, f"No cached reviews for {business_id}")
    
    def test_response_consistency_across_calls(self):
        """Test that responses are consistent across multiple calls"""
        business_id = 'sweet-dreams-bakery-chicago'
        
        # Get multiple responses
        responses = [create_cached_yelp_response(business_id) for _ in range(3)]
        
        # All should have same structure and content
        for i in range(1, len(responses)):
            self.assertEqual(len(responses[0]['reviews']['review']), 
                          len(responses[i]['reviews']['review']))
            
            # Review IDs should be identical
            ids0 = [r['id'] for r in responses[0]['reviews']['review']]
            ids_i = [r['id'] for r in responses[i]['reviews']['review']]
            self.assertEqual(ids0, ids_i)


if __name__ == '__main__':
    # Run the tests
    unittest.main()
