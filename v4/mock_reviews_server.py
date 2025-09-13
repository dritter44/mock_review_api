#!/usr/bin/env python3
"""
Django Mock Reviews API Server
Run with: python manage.py runserver 8000
"""

import os
import sys
import django
from django.conf import settings
from django.core.management import execute_from_command_line
from django.http import JsonResponse, Http404
from django.urls import path
from django.core.wsgi import get_wsgi_application
import random
from datetime import datetime, timedelta
import hashlib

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

# Mock data generators
FIRST_NAMES = [
    'James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer', 'Michael', 'Linda',
    'David', 'Elizabeth', 'William', 'Barbara', 'Richard', 'Susan', 'Joseph', 'Jessica',
    'Thomas', 'Sarah', 'Christopher', 'Karen', 'Charles', 'Nancy', 'Daniel', 'Lisa',
    'Matthew', 'Betty', 'Anthony', 'Helen', 'Mark', 'Sandra', 'Donald', 'Donna',
    'Steven', 'Carol', 'Paul', 'Ruth', 'Andrew', 'Sharon', 'Joshua', 'Michelle',
    'Kenneth', 'Laura', 'Kevin', 'Sarah', 'Brian', 'Kimberly', 'George', 'Deborah',
    'Timothy', 'Dorothy', 'Ronald', 'Lisa', 'Jason', 'Nancy', 'Edward', 'Karen'
]

LAST_NAMES = [
    'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis',
    'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas',
    'Taylor', 'Moore', 'Jackson', 'Martin', 'Lee', 'Perez', 'Thompson', 'White',
    'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson', 'Walker', 'Young',
    'Allen', 'King', 'Wright', 'Scott', 'Torres', 'Nguyen', 'Hill', 'Flores'
]

# Business types and their review templates
BUSINESSES = {
    '67890': {
        'type': 'bakery',
        'name': 'Sweet Dreams Bakery',
        'positive_comments': [
            "Absolutely phenomenal! The croissants were flaky, the bread was perfectly crusty, and the staff was incredibly friendly. The best bakery in town!",
            "Amazing fresh bread and pastries! The sourdough is to die for, and the chocolate croissants are heavenly.",
            "Best bakery I've ever been to! Everything is made fresh daily and you can taste the quality in every bite.",
            "Outstanding service and delicious treats. The cinnamon rolls are massive and perfectly sweet.",
            "This place is a gem! Fresh baked goods every morning, friendly staff, and reasonable prices.",
            "Love this bakery! The artisan breads are incredible and the staff always has great recommendations.",
            "Perfect spot for breakfast pastries. The almond croissants are my favorite - so buttery and delicious!",
            "Fantastic bakery with authentic flavors. The baguettes remind me of Paris!",
        ],
        'neutral_comments': [
            "The pastries were decent, but the coffee was a bit weak for my taste. The service was a little slow, but the place was very busy.",
            "Good selection of baked goods. Prices are fair but not exceptional. Worth a try.",
            "Nice bakery with fresh items. The staff could be more attentive but overall a solid experience.",
            "Decent quality pastries. The location is convenient but parking can be challenging.",
            "Good variety of breads and sweets. Some items were better than others, but generally satisfactory.",
        ],
        'negative_comments': [
            "Very disappointed. The loaf of bread I bought was stale and the cake tasted old. I won't be returning.",
            "Overpriced for what you get. The croissants were dry and the service was unfriendly.",
            "Expected much more based on reviews. The pastries were mediocre at best.",
            "Poor quality control - half the items looked like they'd been sitting out too long.",
        ],
        'replies': {
            'positive': [
                "Thank you so much! We're thrilled you enjoyed your visit. We look forward to seeing you again soon!",
                "We appreciate your kind words! Our bakers work hard to ensure everything is fresh daily.",
                "Thank you for this wonderful review! We're so happy we could make your day sweeter.",
            ],
            'neutral': [
                "Thank you for your honest feedback. We're always working to improve our service and products.",
                "We appreciate your review and will take your suggestions into consideration.",
                "Thanks for visiting us! We hope to exceed your expectations next time.",
            ],
            'negative': [
                "We are so sorry to hear this. We take the freshness of our products very seriously and would like to learn more about your experience. Please contact us directly so we can make this right.",
                "We sincerely apologize for not meeting your expectations. Please give us another chance to show you what we're truly capable of.",
                "Thank you for bringing this to our attention. We've addressed these issues with our team and would love to welcome you back.",
            ]
        }
    },
    '67891': {
        'type': 'restaurant',
        'name': 'Bella Vista Italian',
        'positive_comments': [
            "Incredible Italian food! The pasta is made fresh daily and the sauce is perfection. Highly recommend the seafood linguine!",
            "Authentic Italian dining at its finest. The tiramisu alone is worth the visit!",
            "Amazing atmosphere and even better food. The osso buco was tender and flavorful.",
            "Best Italian restaurant in the area! Great wine selection and attentive service.",
            "Fantastic dining experience! The pizza had the perfect crispy crust and fresh toppings.",
            "Wonderful family restaurant with generous portions and reasonable prices.",
            "The gnocchi was like little pillows of heaven! Outstanding service too.",
            "Cozy atmosphere with delicious homemade pasta. Feels like dining in Italy!",
        ],
        'neutral_comments': [
            "Good food but service was a bit slow. The atmosphere is nice but can get quite loud.",
            "Decent Italian fare. Portions are large but some dishes lack seasoning.",
            "Nice restaurant with standard Italian menu. Nothing extraordinary but solid quality.",
            "Good location and decent food. Prices are reasonable for the portion sizes.",
            "Average Italian restaurant. Some dishes were great, others were just okay.",
        ],
        'negative_comments': [
            "Disappointing experience. The pasta was overcooked and the sauce was bland.",
            "Service was terrible - waited over an hour for our food. When it arrived, it was cold.",
            "Overrated and overpriced. The food didn't live up to the hype.",
            "Poor quality ingredients and inattentive staff. Won't be back.",
        ],
        'replies': {
            'positive': [
                "Grazie mille! We're delighted you enjoyed our authentic Italian cuisine. Arrivederci!",
                "Thank you for this beautiful review! We're honored to be your favorite Italian spot.",
                "We're thrilled you had such a wonderful experience! Come back soon for more delicious food!",
            ],
            'neutral': [
                "Thank you for your feedback. We're continuously working to improve our service and timing.",
                "We appreciate your honest review and will work on addressing your concerns.",
                "Grazie for visiting us! We hope to provide an even better experience next time.",
            ],
            'negative': [
                "We sincerely apologize for this disappointing experience. This is not the standard we strive for. Please contact us directly so we can make this right.",
                "We're truly sorry for the poor service and food quality. We've addressed these issues with our team and hope you'll give us another chance.",
                "Your feedback is valuable to us. We've made improvements since your visit and would love to welcome you back.",
            ]
        }
    },
    '67892': {
        'type': 'coffee_shop',
        'name': 'Brew & Bean Coffee',
        'positive_comments': [
            "Perfect coffee every time! The baristas really know their craft and the atmosphere is so cozy.",
            "Best coffee in town! Love the seasonal drinks and the homemade pastries pair perfectly.",
            "Great local coffee shop with excellent WiFi for working. The cold brew is exceptional!",
            "Friendly staff and consistently great coffee. The latte art is always beautiful too!",
            "Wonderful atmosphere for studying or meeting friends. The Ethiopian blend is outstanding.",
            "Amazing coffee and even better customer service. This place has become my daily routine!",
            "Cozy spot with fantastic coffee and reasonable prices. The breakfast sandwiches are delicious too!",
            "Best cappuccino I've had outside of Italy! The beans are clearly high quality.",
        ],
        'neutral_comments': [
            "Good coffee but can get very crowded during morning rush. Limited seating available.",
            "Decent coffee shop with standard offerings. Prices are fair but nothing stands out.",
            "Nice local spot with good coffee. The service can be inconsistent depending on who's working.",
            "Good atmosphere for working but the WiFi can be spotty. Coffee is solid though.",
            "Average coffee shop experience. Good for a quick caffeine fix but nothing special.",
        ],
        'negative_comments': [
            "Overpriced and the coffee was burnt. Staff seemed disinterested in helping customers.",
            "Terrible service and weak coffee. The pastries were stale and overpriced.",
            "Used to be great but quality has declined. Coffee tastes bitter and staff is unfriendly.",
            "Disappointing experience. Long wait for mediocre coffee and rude baristas.",
        ],
        'replies': {
            'positive': [
                "Thank you so much! We're passionate about great coffee and love serving our community!",
                "We're thrilled you enjoy our coffee and atmosphere! Thanks for being a loyal customer!",
                "Your kind words mean everything to us! We look forward to your next visit!",
            ],
            'neutral': [
                "Thanks for the feedback! We're working on managing our rush hour crowds and improving service.",
                "We appreciate your review and are always looking for ways to enhance the customer experience.",
                "Thank you for visiting us! We'll work on addressing the issues you mentioned.",
            ],
            'negative': [
                "We're so sorry for this poor experience. This doesn't represent our usual standards. Please give us another chance to show you what we're capable of.",
                "We sincerely apologize and want to make this right. Please contact us directly so we can address your concerns.",
                "Thank you for bringing this to our attention. We've made improvements and hope you'll visit us again.",
            ]
        }
    }
}

def generate_profile_photo_url(name):
    """Generate a placeholder profile photo URL with initials"""
    if not name:
        return None
    parts = name.split()
    initials = ''.join([part[0].upper() for part in parts[:2]])
    return f"https://placehold.co/50x50/F0F0F0/000000?text={initials}"

def generate_review_id():
    """Generate a random review ID"""
    chars = 'abcdefghijklmnopqrstuvwxyz0123456789'
    return ''.join(random.choice(chars) for _ in range(15))

def generate_reviews_for_business(account_id, location_id, business_info, num_reviews):
    """Generate reviews for a specific business"""
    reviews = []
    
    # Weight distribution: 60% positive (4-5 stars), 25% neutral (3 stars), 15% negative (1-2 stars)
    ratings_pool = (['FIVE'] * 40 + ['FOUR'] * 20 + ['THREE'] * 25 + 
                   ['TWO'] * 10 + ['ONE'] * 5)
    
    for i in range(num_reviews):
        # Determine if anonymous (10% chance)
        is_anonymous = random.random() < 0.1
        
        # Generate reviewer info
        if is_anonymous:
            reviewer = {
                "displayName": None,
                "profilePhotoUrl": None,
                "isAnonymous": True
            }
        else:
            first_name = random.choice(FIRST_NAMES)
            last_name = random.choice(LAST_NAMES)
            display_name = f"{first_name} {last_name}"
            reviewer = {
                "displayName": display_name,
                "profilePhotoUrl": generate_profile_photo_url(display_name),
                "isAnonymous": False
            }
        
        # Generate rating and comment
        star_rating = random.choice(ratings_pool)
        
        if star_rating in ['FOUR', 'FIVE']:
            comment = random.choice(business_info['positive_comments'])
            reply_type = 'positive'
        elif star_rating == 'THREE':
            comment = random.choice(business_info['neutral_comments'])
            reply_type = 'neutral'
        else:
            comment = random.choice(business_info['negative_comments'])
            reply_type = 'negative'
        
        # Generate timestamps (reviews from last 90 days)
        days_ago = random.randint(1, 90)
        create_time = datetime.utcnow() - timedelta(days=days_ago)
        update_time = create_time
        
        # Generate review reply (80% chance)
        review_reply = None
        if random.random() < 0.8:
            reply_delay = timedelta(hours=random.randint(1, 48))
            reply_comment = random.choice(business_info['replies'][reply_type])
            review_reply = {
                "comment": reply_comment,
                "updateTime": (create_time + reply_delay).strftime("%Y-%m-%dT%H:%M:%SZ")
            }
        
        review_id = str(10000 + i + int(location_id))
        encrypted_id = generate_review_id()
        
        review = {
            "name": f"accounts/{account_id}/locations/{location_id}/reviews/{review_id}",
            "reviewId": encrypted_id,
            "reviewer": reviewer,
            "starRating": star_rating,
            "comment": comment,
            "createTime": create_time.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "updateTime": update_time.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "reviewReply": review_reply
        }
        
        reviews.append(review)
    
    return reviews

# Generate all reviews data
ALL_REVIEWS = {}
account_id = "12345"

for location_id, business_info in BUSINESSES.items():
    reviews = generate_reviews_for_business(account_id, location_id, business_info, 33)
    for review in reviews:
        key = f"{account_id}_{location_id}_{review['name'].split('/')[-1]}"
        ALL_REVIEWS[key] = review

# Add one extra review to reach 100 total
extra_review = generate_reviews_for_business(account_id, "67890", BUSINESSES["67890"], 1)[0]
key = f"{account_id}_67890_{extra_review['name'].split('/')[-1]}"
ALL_REVIEWS[key] = extra_review

def facebook_graph_ratings(request, page_id):
    """Facebook Graph API ratings endpoint"""
    # Validate access token (mock validation)
    access_token = request.GET.get('access_token')
    if not access_token:
        return JsonResponse({"error": {"message": "Access token required"}}, status=400)
    
    # Get business info from page ID
    if page_id not in FACEBOOK_PAGES:
        return JsonResponse({"error": {"message": "Invalid page ID"}}, status=404)
    
    business_info = FACEBOOK_PAGES[page_id]
    location_id = business_info['business_id']
    
    # Get all reviews for this business from our mock data
    business_reviews = []
    for key, review in ALL_REVIEWS.items():
        if key.startswith(f"12345_{location_id}_"):
            business_reviews.append(review)
    
    # Convert to Facebook format
    facebook_reviews = convert_to_facebook_format(business_reviews, page_id)
    
    # Pagination parameters
    limit = int(request.GET.get('limit', 25))
    after = request.GET.get('after', '')
    
    # Simple pagination simulation
    start_index = 0
    if after:
        try:
            start_index = int(base64.b64decode(after + '==').decode())
        except:
            start_index = 0
    
    end_index = start_index + limit
    paginated_reviews = facebook_reviews[start_index:end_index]
    
    # Generate pagination cursors
    before_cursor = generate_cursor()
    after_cursor = generate_cursor()
    
    response_data = {
        "data": paginated_reviews
    }
    
    # Add pagination if there are more results
    if len(facebook_reviews) > end_index or start_index > 0:
        next_after = base64.b64encode(str(end_index).encode()).decode().rstrip('=')
        response_data["paging"] = {
            "cursors": {
                "before": before_cursor,
                "after": after_cursor
            },
            "next": f"https://graph.facebook.com/v19.0/{page_id}/ratings?fields=reviewer,review_text,recommendation_type,rating,created_time&limit={limit}&after={next_after}&access_token={access_token}"
        }
    
    return JsonResponse(response_data)

def yelp_business_reviews(request, business_id):
    """Yelp API business reviews endpoint"""
    
    # Find the corresponding location_id for this business
    location_id = None
    for yelp_id, biz_info in YELP_BUSINESSES.items():
        if yelp_id == business_id:
            location_id = biz_info['business_id']
            break
    
    if not location_id:
        return JsonResponse({"error": {"message": "Business not found"}}, status=404)
    
    # Get all reviews for this business from our mock data
    business_reviews = []
    for key, review in ALL_REVIEWS.items():
        if key.startswith(f"12345_{location_id}_"):
            business_reviews.append(review)
    
    # Convert to Yelp format
    yelp_reviews = convert_to_yelp_format(business_reviews, location_id)
    
    response_data = {
        "reviews": {
            "review": yelp_reviews
        }
    }
    
    return JsonResponse(response_data)

def get_google_reviews(request, account_id, location_id, review_id):
    """API endpoint to get a specific review"""
    key = f"{account_id}_{location_id}_{review_id}"
    
    if key in ALL_REVIEWS:
        return JsonResponse(ALL_REVIEWS[key])
    else:
        raise Http404("Review not found")

def list_all_reviews(request):
    """Helper endpoint to see all available reviews"""
    return JsonResponse({
        "total_reviews": len(ALL_REVIEWS),
        "reviews": list(ALL_REVIEWS.values())
    })

def list_reviews_by_business(request, account_id, location_id):
    """Helper endpoint to list reviews for a specific business"""
    business_reviews = []
    for key, review in ALL_REVIEWS.items():
        if key.startswith(f"{account_id}_{location_id}_"):
            business_reviews.append(review)
    
    business_name = BUSINESSES.get(location_id, {}).get('name', 'Unknown Business')
    
    return JsonResponse({
        "business": business_name,
        "location_id": location_id,
        "total_reviews": len(business_reviews),
        "reviews": business_reviews
    })

# URL patterns
urlpatterns = [
    # Google Reviews API endpoints
    path('accounts/<str:account_id>/locations/<str:location_id>/reviews/<str:review_id>/', 
         get_google_reviews, name='get_google_reviews'),
    path('accounts/<str:account_id>/locations/<str:location_id>/reviews/', 
         list_reviews_by_business, name='list_reviews_by_business'),
    path('reviews/', list_all_reviews, name='list_all_reviews'),
    
    # Facebook Graph API endpoint
    path('graph/v19.0/<str:page_id>/ratings', facebook_graph_ratings, name='facebook_graph_ratings'),
    
    # Yelp API endpoint  
    path('elpy/v3/private/businesses/<str:business_id>/reviews', yelp_business_reviews, name='yelp_business_reviews'),
]

# WSGI application
application = get_wsgi_application()

if __name__ == '__main__':
    # Run the development server
    if len(sys.argv) == 1:
        sys.argv.append('runserver')
        sys.argv.append('8000')
    
    execute_from_command_line(sys.argv)