"""
Yelp API Mock Data Creator
Generates native mock data in Yelp Private Reviews API format
"""

import random
from datetime import datetime, timedelta

# Yelp Business IDs mapping
YELP_BUSINESSES = {
    'sweet-dreams-bakery-chicago': {
        'business_id': '67890',
        'name': 'Sweet Dreams Bakery'
    },
    'bella-vista-italian-chicago': {
        'business_id': '67891',
        'name': 'Bella Vista Italian'
    },
    'brew-bean-coffee-chicago': {
        'business_id': '67892',
        'name': 'Brew & Bean Coffee'
    },
    'reither-solutions-llc-chicago': {
        'business_id': '67893',
        'name': 'Reither Solutions LLC'
    }
}

# Sample review data for different business types
BAKERY_REVIEWS = [
    {
        "rating": 5,
        "text": "Absolutely amazing pastries! The croissants are flaky and buttery, just like in Paris. The staff is incredibly friendly and the atmosphere is cozy. Will definitely be back for more of those incredible chocolate eclairs.",
        "user_name": "Sarah M.",
        "days_ago": 3
    },
    {
        "rating": 4,
        "text": "Great selection of baked goods. The sourdough bread is fantastic and the cookies are perfectly chewy. Only downside is it gets quite crowded on weekends, but that's a testament to how good it is!",
        "user_name": "Michael R.",
        "days_ago": 7
    },
    {
        "rating": 5,
        "text": "This place is a hidden gem! The custom birthday cake they made for my daughter was not only beautiful but absolutely delicious. Everyone at the party was asking where we got it from.",
        "user_name": "Jennifer L.",
        "days_ago": 12
    },
    {
        "rating": 3,
        "text": "Decent pastries but a bit overpriced for the portion sizes. The coffee is good though and the location is convenient. Service was quick despite the long line.",
        "user_name": "David K.",
        "days_ago": 18
    }
]

ITALIAN_REVIEWS = [
    {
        "rating": 5,
        "text": "Authentic Italian cuisine at its finest! The pasta is made fresh daily and you can taste the difference. The tiramisu is to die for. Felt like I was transported to a little trattoria in Rome.",
        "user_name": "Maria G.",
        "days_ago": 2
    },
    {
        "rating": 4,
        "text": "Excellent food and great wine selection. The osso buco was perfectly tender and the risotto was creamy. Service was attentive but not overbearing. Perfect for a romantic dinner.",
        "user_name": "Robert T.",
        "days_ago": 8
    },
    {
        "rating": 5,
        "text": "Best Italian restaurant in the city! The owner, Giuseppe, came to our table and recommended the perfect wine pairing. The seafood linguine was exceptional. Can't wait to come back.",
        "user_name": "Lisa A.",
        "days_ago": 15
    },
    {
        "rating": 2,
        "text": "Food was okay but service was very slow. We waited 45 minutes for our entrees and the restaurant wasn't even that busy. The prices are quite high for what you get.",
        "user_name": "John P.",
        "days_ago": 25
    }
]

COFFEE_REVIEWS = [
    {
        "rating": 5,
        "text": "Best coffee in the neighborhood! They roast their own beans and you can really taste the quality. The baristas are knowledgeable and can recommend the perfect blend for your taste preferences.",
        "user_name": "Amanda C.",
        "days_ago": 1
    },
    {
        "rating": 4,
        "text": "Great atmosphere for working or studying. Fast WiFi, comfortable seating, and excellent espresso drinks. The breakfast sandwiches are also surprisingly good. My go-to morning spot.",
        "user_name": "Tom H.",
        "days_ago": 5
    },
    {
        "rating": 5,
        "text": "Discovered this place last week and I'm already a regular! The cold brew is smooth and perfectly balanced. The staff remembers your order, which is a nice personal touch.",
        "user_name": "Rachel W.",
        "days_ago": 9
    },
    {
        "rating": 3,
        "text": "Coffee is good but limited food options. Gets very crowded during morning rush hour and there's often no seating available. Could use better organization for ordering during peak times.",
        "user_name": "Chris B.",
        "days_ago": 14
    }
]

TECHNOLOGY_CONSULTING_REVIEWS = [
    {
        "rating": 5,
        "text": "Outstanding technology consulting! Reither Solutions helped us modernize our entire IT infrastructure and the results have been incredible. Professional, knowledgeable team that delivered exactly what they promised. Highly recommend!",
        "user_name": "Mark T.",
        "days_ago": 4
    },
    {
        "rating": 4,
        "text": "Great experience with Reither Solutions. They helped us migrate to the cloud and the process was smooth. The team was responsive and knowledgeable, though the project took a bit longer than initially estimated.",
        "user_name": "Sarah K.",
        "days_ago": 11
    },
    {
        "rating": 5,
        "text": "Exceptional service! Reither Solutions transformed our business processes and increased our efficiency significantly. The cybersecurity implementation was flawless and their training sessions were incredibly helpful.",
        "user_name": "David L.",
        "days_ago": 18
    },
    {
        "rating": 3,
        "text": "Decent consulting services. The technical work was solid but communication could have been better throughout the project. Some delays in delivery but the final solution works well.",
        "user_name": "Jennifer M.",
        "days_ago": 22
    },
    {
        "rating": 5,
        "text": "Best consulting firm we've worked with! Reither Solutions understood our needs immediately and provided innovative solutions that exceeded our expectations. The custom software they built is perfect for our business.",
        "user_name": "Robert H.",
        "days_ago": 28
    },
    {
        "rating": 2,
        "text": "Disappointing experience. The project was delivered late and didn't meet our requirements. Poor communication throughout the process and the final solution required significant additional work from our team.",
        "user_name": "Lisa P.",
        "days_ago": 35
    }
]

def generate_yelp_image_url():
    """Generate a Yelp-style image URL"""
    hash_part = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_', k=22))
    return f"https://s3-media{random.randint(1,4)}.fl.yelpcdn.com/photo/{hash_part}/o.jpg"

def generate_review_id():
    """Generate a Yelp-style review ID"""
    return ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_', k=22))

def generate_business_response(rating, business_name):
    """Generate business responses for some reviews"""
    # Only respond to some reviews (about 40% chance)
    # if random.random() > 0.4:
    #     return None
        
    if rating <= 2:
        responses = [
            f"Thank you for your feedback. We take all comments seriously and would love to make things right. Please contact us directly at {business_name.lower().replace(' ', '')}@email.com so we can address your concerns.",
            f"We appreciate you taking the time to share your experience. We're sorry to hear we didn't meet your expectations and would welcome the opportunity to improve. Please reach out to our manager directly.",
            f"Your feedback is valuable to us. We're continuously working to improve our service and would appreciate the chance to discuss your experience further. Thank you for giving us the opportunity to do better."
        ]
    else:
        responses = [
            f"Thank you so much for the wonderful review! We're thrilled to hear you enjoyed your experience at {business_name}. We look forward to serving you again soon!",
            f"We're so grateful for customers like you! Thank you for taking the time to share your positive experience. It means the world to our team.",
            f"What a fantastic review! We're delighted that you had such a great time with us. Thank you for choosing {business_name} and for spreading the word!"
        ]
    
    response_text = random.choice(responses)
    
    # Generate response time (1-7 days after review)
    response_time = datetime.now() - timedelta(days=random.randint(1, 7))
    
    business_roles = ['OWNER', 'MANAGER', 'CUSTOMER_SERVICE']
    role = random.choice(business_roles)
    
    if role == 'OWNER':
        responder_name = f"{business_name} Owner"
    elif role == 'MANAGER':
        responder_name = f"{business_name} Management"
    else:
        responder_name = f"{business_name} Team"
    
    return {
        "text": response_text,
        "time_created": response_time.isoformat() + "+00:00",
        "business_user": {
            "name": responder_name,
            "role": role,
            "photo_url": generate_yelp_image_url()
        }
    }

def generate_yelp_reviews(business_id):
    """Generate native Yelp reviews for a specific business"""
    if business_id not in YELP_BUSINESSES:
        return []
    
    business_info = YELP_BUSINESSES[business_id]
    business_name = business_info['name']
    
    # Select appropriate review template based on business type
    if 'bakery' in business_id.lower():
        review_templates = BAKERY_REVIEWS
    elif 'italian' in business_id.lower():
        review_templates = ITALIAN_REVIEWS
    elif 'coffee' in business_id.lower():
        review_templates = COFFEE_REVIEWS
    elif 'solutions' in business_id.lower():
        review_templates = TECHNOLOGY_CONSULTING_REVIEWS
    else:
        # Default to bakery reviews
        review_templates = BAKERY_REVIEWS
    
    yelp_reviews = []
    
    # Generate 3-6 reviews per business
    num_reviews = random.randint(3, 6)
    selected_templates = random.sample(review_templates, min(num_reviews, len(review_templates)))
    
    for template in selected_templates:
        review_time = datetime.now() - timedelta(days=template['days_ago'])
        review_id = generate_review_id()
        
        # Generate Yelp review URL
        yelp_url = f"https://www.yelp.com/biz/{business_id}?adjust_creative=Ey_LbvkpsGAECYM_cP_3Jw&hrid={review_id}&utm_campaign=yelp_api_v3&utm_medium=api_v3_graphql&utm_source=Ey_LbvkpsGAECYM_cP_3Jw"
        
        yelp_review = {
            "time_created": review_time.strftime('%Y-%m-%d %H:%M:%S'),
            "id": review_id,
            "rating": template['rating'],
            "text": template['text'],
            "url": yelp_url,
            "user": {
                "name": template['user_name'],
                "image_url": generate_yelp_image_url()
            },
            "public_response": generate_business_response(template['rating'], business_name)
        }
        
        yelp_reviews.append(yelp_review)
    
    # Sort reviews by date (newest first)
    yelp_reviews.sort(key=lambda x: x['time_created'], reverse=True)
    
    return yelp_reviews

def get_yelp_reviews_for_business(business_id):
    """Get all Yelp reviews for a specific business"""
    return generate_yelp_reviews(business_id)

def create_yelp_response(business_id):
    """Create a complete Yelp Private Reviews API response"""
    yelp_reviews = get_yelp_reviews_for_business(business_id)
    
    response_data = {
        "reviews": {
            "review": yelp_reviews
        }
    }
    
    return response_data

# Pre-generate reviews for consistent responses
_cached_reviews = {}

def get_cached_yelp_reviews(business_id):
    """Get cached reviews to ensure consistency across requests"""
    if business_id not in _cached_reviews:
        _cached_reviews[business_id] = generate_yelp_reviews(business_id)
    return _cached_reviews[business_id]

def create_cached_yelp_response(business_id):
    """Create a complete Yelp API response with cached data"""
    yelp_reviews = get_cached_yelp_reviews(business_id)
    
    response_data = {
        "reviews": {
            "review": yelp_reviews
        }
    }
    
    return response_data