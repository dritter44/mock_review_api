"""
Yelp API Endpoints
Handles Yelp Business Reviews API requests
"""

from django.http import JsonResponse, Http404
from django.urls import path
from data_factory.yelp_data.yelp_data_creator import create_cached_yelp_response, YELP_BUSINESSES

def yelp_business_reviews(request, business_id):
    """
    API endpoint to get reviews for a specific Yelp business
    
    Args:
        request: Django HTTP request object
        business_id: Yelp business identifier (e.g., 'sweet-dreams-bakery-chicago')
        
    Returns:
        JsonResponse with Yelp-formatted review data
    """
    # Check if the business_id exists in our data
    if business_id not in YELP_BUSINESSES:
        raise Http404(f"Business with ID '{business_id}' not found")
    
    try:
        # Get the formatted Yelp response data
        response_data = create_cached_yelp_response(business_id)
        return JsonResponse(response_data)
    
    except Exception as e:
        # Handle any errors in data generation
        return JsonResponse({
            "error": "Unable to retrieve reviews",
            "message": str(e)
        }, status=500)

def list_yelp_businesses(request):
    """
    Helper endpoint to list all available Yelp businesses
    
    Returns:
        JsonResponse with list of available business IDs and names
    """
    businesses_info = {}
    for business_id, info in YELP_BUSINESSES.items():
        businesses_info[business_id] = {
            "name": info["name"],
            "business_id": info["business_id"]
        }
    
    return JsonResponse({
        "total_businesses": len(YELP_BUSINESSES),
        "businesses": businesses_info
    })

# URL patterns for Yelp API
yelp_urlpatterns = [
    path('yelp/v3/private/businesses/<str:business_id>/reviews', 
         yelp_business_reviews, name='yelp_business_reviews'),
    path('yelp/businesses/', 
         list_yelp_businesses, name='list_yelp_businesses'),
]