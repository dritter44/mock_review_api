"""
Google Reviews API Mock Data Creator
Generates mock data in Google Reviews API format
"""

import random
from datetime import datetime, timedelta

# Mock data for generating realistic names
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
    },
    '67893': {
        'type': 'technology_consulting',
        'name': 'Reither Solutions LLC',
        'positive_comments': [
            "Outstanding technology consulting! Reither Solutions helped us modernize our entire IT infrastructure. Professional, knowledgeable, and delivered on time.",
            "Exceptional service and expertise. The team at Reither Solutions transformed our business processes and increased our efficiency by 40%.",
            "Best consulting firm we've worked with! They understood our needs immediately and provided innovative solutions that exceeded our expectations.",
            "Highly recommend Reither Solutions! Their cloud migration strategy saved us thousands and improved our system reliability significantly.",
            "Professional, responsive, and incredibly skilled. Reither Solutions delivered a custom software solution that perfectly fits our business needs.",
            "Outstanding cybersecurity implementation! The team at Reither Solutions secured our network and provided excellent training for our staff.",
            "Fantastic project management and technical expertise. Reither Solutions completed our digital transformation ahead of schedule and under budget.",
            "Excellent customer service and technical knowledge. Reither Solutions helped us integrate new systems seamlessly with minimal downtime.",
        ],
        'neutral_comments': [
            "Good consulting services overall. The team is knowledgeable but project timelines could be more accurate. Decent value for the price.",
            "Solid technical work but communication could be improved. Some delays in project delivery but the final result was satisfactory.",
            "Professional team with good expertise. The project was completed successfully but took longer than initially estimated.",
            "Decent consulting services. The technical solutions work well but the documentation could be more comprehensive.",
            "Good experience overall. The team is competent but could be more proactive in providing updates during the project.",
        ],
        'negative_comments': [
            "Disappointing experience. The project was delivered late and didn't meet our requirements. Poor communication throughout the process.",
            "Overpriced for what we received. The solution didn't work as promised and required significant additional work from our internal team.",
            "Unprofessional service and missed deadlines. The final deliverable was subpar and didn't address our core business needs.",
            "Poor project management and lack of follow-through. We had to hire another firm to fix the issues Reither Solutions created.",
        ],
        'replies': {
            'positive': [
                "Thank you so much for this wonderful review! We're thrilled that our solutions exceeded your expectations. We look forward to continuing our partnership!",
                "We're honored by your kind words! It's our pleasure to help businesses achieve their technology goals. Thank you for choosing Reither Solutions!",
                "Your feedback means everything to us! We're committed to delivering exceptional results and are delighted we could make a positive impact on your business.",
            ],
            'neutral': [
                "Thank you for your honest feedback. We're continuously working to improve our project management and communication processes.",
                "We appreciate your review and will take your suggestions to heart. We're committed to enhancing our service delivery and documentation.",
                "Thank you for your feedback. We're implementing new processes to ensure better timeline accuracy and proactive communication.",
            ],
            'negative': [
                "We sincerely apologize for not meeting your expectations. This is not the standard we strive for. Please contact us directly so we can address these issues and make things right.",
                "We're truly sorry for the poor experience. We take full responsibility and would like the opportunity to discuss how we can resolve these concerns.",
                "Thank you for bringing this to our attention. We've implemented new quality control measures and would appreciate the chance to demonstrate our improved service standards.",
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

def create_all_google_reviews():
    """Generate all Google reviews data"""
    all_reviews = {}
    account_id = "12345"
    
    for location_id, business_info in BUSINESSES.items():
        reviews = generate_reviews_for_business(account_id, location_id, business_info, 33)
        for review in reviews:
            key = f"{account_id}_{location_id}_{review['name'].split('/')[-1]}"
            all_reviews[key] = review
    
    # Add one extra review to reach 100 total
    extra_review = generate_reviews_for_business(account_id, "67890", BUSINESSES["67890"], 1)[0]
    key = f"{account_id}_67890_{extra_review['name'].split('/')[-1]}"
    all_reviews[key] = extra_review
    
    return all_reviews

# Generate the reviews data
ALL_GOOGLE_REVIEWS = create_all_google_reviews()