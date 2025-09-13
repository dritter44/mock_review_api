"""
Google My Business (GMB) API Endpoints
Handles Google Reviews API requests
"""

from django.http import JsonResponse, Http404
from django.urls import path
from data_factory.google_data.google_data_creator import ALL_GOOGLE_REVIEWS, BUSINESSES

def get_google_reviews(request, account_id, location_id, review_id):
    """API endpoint to get a specific review"""
    key = f"{account_id}_{location_id}_{review_id}"
    
    if key in ALL_GOOGLE_REVIEWS:
        return JsonResponse(ALL_GOOGLE_REVIEWS[key])
    else:
        raise Http404("Review not found")

def list_all_reviews(request):
    """Helper endpoint to see all available reviews"""
    return JsonResponse({
        "total_reviews": len(ALL_GOOGLE_REVIEWS),
        "reviews": list(ALL_GOOGLE_REVIEWS.values())
    })

def list_reviews_by_business(request, account_id, location_id):
    """Helper endpoint to list reviews for a specific business"""
    business_reviews = []
    for key, review in ALL_GOOGLE_REVIEWS.items():
        if key.startswith(f"{account_id}_{location_id}_"):
            business_reviews.append(review)
    
    business_name = BUSINESSES.get(location_id, {}).get('name', 'Unknown Business')
    
    return JsonResponse({
        "business": business_name,
        "location_id": location_id,
        "total_reviews": len(business_reviews),
        "reviews": business_reviews
    })

# URL patterns for GMB API
gmb_urlpatterns = [
    path('accounts/<str:account_id>/locations/<str:location_id>/reviews/<str:review_id>/', 
         get_google_reviews, name='get_google_reviews'),
    path('accounts/<str:account_id>/locations/<str:location_id>/reviews/', 
         list_reviews_by_business, name='list_reviews_by_business'),
    path('reviews/', list_all_reviews, name='list_all_reviews'),
]