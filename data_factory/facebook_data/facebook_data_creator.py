"""
Facebook Graph API Mock Data Creator
Generates native mock data in Facebook Graph API format
"""

import random
import base64
from datetime import datetime, timedelta

# Facebook Page IDs mapping to businesses
FACEBOOK_PAGES = {
    'page123': {
        'business_id': '67890',
        'name': 'Sweet Dreams Bakery'
    },
    'page456': {
        'business_id': '67891', 
        'name': 'Bella Vista Italian'
    },
    'page789': {
        'business_id': '67892',
        'name': 'Brew & Bean Coffee'
    },
    'page101': {
        'business_id': '67893',
        'name': 'Reither Solutions LLC'
    }
}

# Sample review data for different business types
BAKERY_REVIEWS = [
    {
        "rating": 5,
        "text": "Love this bakery! Their croissants are the best I've had outside of France. The staff is always friendly and the atmosphere is so welcoming. My kids love the chocolate chip cookies!",
        "reviewer_name": "Michelle Johnson",
        "days_ago": 2
    },
    {
        "rating": 4,
        "text": "Great variety of pastries and breads. The sourdough is fantastic and their custom cakes are beautiful. Sometimes a bit busy on weekends but worth the wait!",
        "reviewer_name": "Robert Chen",
        "days_ago": 6
    },
    {
        "rating": 5,
        "text": "Best bakery in town! The owner remembers my usual order and always has fresh recommendations. Their seasonal items are creative and delicious. Highly recommend!",
        "reviewer_name": "Sarah Williams",
        "days_ago": 10
    },
    {
        "rating": 3,
        "text": "Good pastries but a bit pricey. The coffee is decent and they have nice seating area. Service is friendly but can be slow during rush hours.",
        "reviewer_name": "Mark Thompson",
        "days_ago": 16
    },
    {
        "rating": 5,
        "text": "Amazing custom birthday cake for my daughter's party! Not only was it beautiful but tasted incredible. Everyone was asking where I got it. Will definitely be back!",
        "reviewer_name": "Lisa Martinez",
        "days_ago": 22
    }
]

ITALIAN_REVIEWS = [
    {
        "rating": 5,
        "text": "Authentic Italian dining at its finest! The pasta is made fresh daily and the sauces are incredible. Feels like eating at a family restaurant in Italy. Giuseppe, the owner, is so welcoming!",
        "reviewer_name": "Antonio Rodriguez",
        "days_ago": 1
    },
    {
        "rating": 4,
        "text": "Excellent food and great wine selection. The osso buco was perfectly cooked and the tiramisu was divine. Perfect spot for date night. Will definitely return!",
        "reviewer_name": "Emily Davis",
        "days_ago": 5
    },
    {
        "rating": 5,
        "text": "This place transports you straight to Italy! The flavors are authentic, portions are generous, and the service is impeccable. The seafood risotto is a must-try!",
        "reviewer_name": "Michael Brown",
        "days_ago": 12
    },
    {
        "rating": 2,
        "text": "Food was okay but service was disappointing. Waited over an hour for our main courses. The prices are quite high for what you get. Atmosphere is nice though.",
        "reviewer_name": "Jessica Taylor",
        "days_ago": 20
    },
    {
        "rating": 4,
        "text": "Really good Italian food with reasonable prices. The pizza is wood-fired and delicious. Staff is knowledgeable about the menu and wine pairings. Great family atmosphere!",
        "reviewer_name": "David Wilson",
        "days_ago": 28
    }
]

COFFEE_REVIEWS = [
    {
        "rating": 5,
        "text": "Best coffee shop in the area! They roast their own beans and you can really taste the quality. The baristas are skilled and passionate about their craft. Great place to work too!",
        "reviewer_name": "Amanda Garcia",
        "days_ago": 1
    },
    {
        "rating": 4,
        "text": "Love the atmosphere here - perfect for studying or catching up with friends. The cold brew is smooth and the pastries are fresh. WiFi is reliable and seating is comfortable.",
        "reviewer_name": "Kevin Lee",
        "days_ago": 4
    },
    {
        "rating": 5,
        "text": "Discovered this gem last month and now I'm a regular! The staff remembers my order and the coffee is consistently excellent. Their seasonal drinks are creative and delicious.",
        "reviewer_name": "Rachel Adams",
        "days_ago": 8
    },
    {
        "rating": 3,
        "text": "Good coffee but limited food options. Gets very crowded in the mornings and finding a seat can be challenging. The espresso drinks are well-made though.",
        "reviewer_name": "Christopher Moore",
        "days_ago": 15
    },
    {
        "rating": 4,
        "text": "Great local coffee shop with friendly staff. They support local artists by displaying their work. The breakfast sandwiches are surprisingly good. Nice community feel!",
        "reviewer_name": "Jennifer White",
        "days_ago": 21
    }
]

TECHNOLOGY_CONSULTING_REVIEWS = [
    {
        "rating": 5,
        "text": "Outstanding technology consulting! Reither Solutions helped us modernize our entire IT infrastructure and the results have been incredible. Professional, knowledgeable team that delivered exactly what they promised. Highly recommend!",
        "reviewer_name": "Mark Thompson",
        "days_ago": 3
    },
    {
        "rating": 4,
        "text": "Great experience with Reither Solutions. They helped us migrate to the cloud and the process was smooth. The team was responsive and knowledgeable, though the project took a bit longer than initially estimated.",
        "reviewer_name": "Sarah Kim",
        "days_ago": 9
    },
    {
        "rating": 5,
        "text": "Exceptional service! Reither Solutions transformed our business processes and increased our efficiency significantly. The cybersecurity implementation was flawless and their training sessions were incredibly helpful.",
        "reviewer_name": "David Liu",
        "days_ago": 16
    },
    {
        "rating": 3,
        "text": "Decent consulting services. The technical work was solid but communication could have been better throughout the project. Some delays in delivery but the final solution works well.",
        "reviewer_name": "Jennifer Martinez",
        "days_ago": 24
    },
    {
        "rating": 5,
        "text": "Best consulting firm we've worked with! Reither Solutions understood our needs immediately and provided innovative solutions that exceeded our expectations. The custom software they built is perfect for our business.",
        "reviewer_name": "Robert Harris",
        "days_ago": 31
    },
    {
        "rating": 2,
        "text": "Disappointing experience. The project was delivered late and didn't meet our requirements. Poor communication throughout the process and the final solution required significant additional work from our team.",
        "reviewer_name": "Lisa Peterson",
        "days_ago": 38
    },
    {
        "rating": 4,
        "text": "Good technical expertise and reasonable pricing. Reither Solutions helped us with our digital transformation. The team is competent but could be more proactive in providing updates during the project.",
        "reviewer_name": "Michael Chang",
        "days_ago": 45
    }
]

def generate_facebook_user_id():
    """Generate a Facebook-style numeric user ID"""
    return str(random.randint(100000000000000, 999999999999999))

def generate_cursor():
    """Generate a Facebook-style cursor token"""
    return base64.b64encode(''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789', k=32)).encode()).decode()[:10] + '...'

def get_recommendation_type(rating):
    """Convert rating to Facebook recommendation type"""
    if rating >= 4:
        return 'positive'
    elif rating == 3:
        return 'neutral'
    else:
        return 'negative'

def generate_facebook_reviews(page_id):
    """Generate native Facebook reviews for a specific page"""
    if page_id not in FACEBOOK_PAGES:
        return []
    
    page_info = FACEBOOK_PAGES[page_id]
    page_name = page_info['name']
    
    # Select appropriate review template based on business type
    if 'bakery' in page_name.lower():
        review_templates = BAKERY_REVIEWS
    elif 'italian' in page_name.lower():
        review_templates = ITALIAN_REVIEWS
    elif 'coffee' in page_name.lower():
        review_templates = COFFEE_REVIEWS
    elif 'solutions' in page_name.lower():
        review_templates = TECHNOLOGY_CONSULTING_REVIEWS
    else:
        # Default to bakery reviews
        review_templates = BAKERY_REVIEWS
    
    facebook_reviews = []
    
    # Generate 4-7 reviews per page
    num_reviews = random.randint(4, 7)
    selected_templates = random.sample(review_templates, min(num_reviews, len(review_templates)))
    
    for template in selected_templates:
        review_time = datetime.now() - timedelta(days=template['days_ago'])
        
        facebook_review = {
            "reviewer": {
                "id": generate_facebook_user_id(),
                "name": template['reviewer_name']
            },
            "review_text": template['text'],
            "recommendation_type": get_recommendation_type(template['rating']),
            "rating": template['rating'],
            "created_time": review_time.strftime('%Y-%m-%dT%H:%M:%S+0000')
        }
        
        facebook_reviews.append(facebook_review)
    
    # Sort reviews by date (newest first)
    facebook_reviews.sort(key=lambda x: x['created_time'], reverse=True)
    
    return facebook_reviews

def get_facebook_reviews_for_page(page_id):
    """Get all Facebook reviews for a specific page"""
    return generate_facebook_reviews(page_id)

def create_facebook_response(page_id, limit=25, after=''):
    """Create a complete Facebook API response with pagination"""
    facebook_reviews = get_cached_facebook_reviews(page_id)
    
    # Simple pagination simulation
    start_index = 0
    if after:
        try:
            # Decode the pagination cursor
            start_index = int(base64.b64decode(after + '==').decode())
        except:
            start_index = 0
    
    end_index = start_index + limit
    paginated_reviews = facebook_reviews[start_index:end_index]
    
    response_data = {
        "data": paginated_reviews
    }
    
    # Add pagination if there are more results
    if len(facebook_reviews) > end_index or start_index > 0:
        # Generate next page cursor
        next_after = base64.b64encode(str(end_index).encode()).decode().rstrip('=')
        
        # Generate cursors for pagination
        before_cursor = generate_cursor()
        after_cursor = generate_cursor()
        
        response_data["paging"] = {
            "cursors": {
                "before": before_cursor,
                "after": after_cursor
            },
            "next": f"https://graph.facebook.com/v19.0/{page_id}/ratings?fields=reviewer,review_text,recommendation_type,rating,created_time&limit={limit}&after={next_after}"
        }
    
    return response_data

# Pre-generate reviews for consistent responses
_cached_reviews = {}

def get_cached_facebook_reviews(page_id):
    """Get cached reviews to ensure consistency across requests"""
    if page_id not in _cached_reviews:
        _cached_reviews[page_id] = generate_facebook_reviews(page_id)
    return _cached_reviews[page_id]

def create_cached_facebook_response(page_id, limit=25, after=''):
    """Create a complete Facebook API response with cached data"""
    facebook_reviews = get_cached_facebook_reviews(page_id)
    
    # Simple pagination simulation
    start_index = 0
    if after:
        try:
            start_index = int(base64.b64decode(after + '==').decode())
        except:
            start_index = 0
    
    end_index = start_index + limit
    paginated_reviews = facebook_reviews[start_index:end_index]
    
    response_data = {
        "data": paginated_reviews
    }
    
    # Add pagination if there are more results
    if len(facebook_reviews) > end_index or start_index > 0:
        next_after = base64.b64encode(str(end_index).encode()).decode().rstrip('=')
        before_cursor = generate_cursor()
        after_cursor = generate_cursor()
        
        response_data["paging"] = {
            "cursors": {
                "before": before_cursor,
                "after": after_cursor
            },
            "next": f"https://graph.facebook.com/v19.0/{page_id}/ratings?fields=reviewer,review_text,recommendation_type,rating,created_time&limit={limit}&after={next_after}"
        }
    
    return response_data

def get_page_summary_stats(page_id):
    """Generate summary statistics for a Facebook page"""
    if page_id not in FACEBOOK_PAGES:
        return {}
    
    reviews = get_cached_facebook_reviews(page_id)
    
    if not reviews:
        return {
            "total_count": 0,
            "average_rating": 0,
            "rating_distribution": {"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}
        }
    
    ratings = [review['rating'] for review in reviews]
    
    # Calculate rating distribution
    rating_dist = {"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}
    for rating in ratings:
        rating_dist[str(rating)] += 1
    
    return {
        "total_count": len(reviews),
        "average_rating": round(sum(ratings) / len(ratings), 1),
        "rating_distribution": rating_dist,
        "recommendation_summary": {
            "positive": len([r for r in reviews if r['recommendation_type'] == 'positive']),
            "neutral": len([r for r in reviews if r['recommendation_type'] == 'neutral']),
            "negative": len([r for r in reviews if r['recommendation_type'] == 'negative'])
        }
    }