"""
Facebook Graph API Endpoints
Handles Facebook Page Ratings API requests
"""

from django.http import JsonResponse, Http404
from django.urls import path
from data_factory.facebook_data.facebook_data_creator import create_cached_facebook_response, FACEBOOK_PAGES

def facebook_graph_ratings(request, page_id):
    """
    API endpoint to get ratings/reviews for a specific Facebook page
    
    Args:
        request: Django HTTP request object
        page_id: Facebook page identifier (e.g., 'page123')
        
    URL Parameters:
        limit: Number of reviews to return (default: 25)
        after: Pagination cursor for getting next page of results
        
    Returns:
        JsonResponse with Facebook Graph API formatted review data
    """
    # Check if the page_id exists in our data
    if page_id not in FACEBOOK_PAGES:
        raise Http404(f"Page with ID '{page_id}' not found")
    
    try:
        # Get pagination parameters from request
        limit = int(request.GET.get('limit', 25))
        after = request.GET.get('after', '')
        
        # Validate limit parameter
        if limit < 1 or limit > 100:
            return JsonResponse({
                "error": "Invalid limit",
                "message": "Limit must be between 1 and 100"
            }, status=400)
        
        # Get the formatted Facebook response data
        response_data = create_cached_facebook_response(page_id, limit=limit, after=after)
        return JsonResponse(response_data)
    
    except ValueError as e:
        # Handle invalid limit parameter
        return JsonResponse({
            "error": "Invalid parameter",
            "message": "Limit must be a valid integer"
        }, status=400)
    
    except Exception as e:
        # Handle any other errors in data generation
        return JsonResponse({
            "error": "Unable to retrieve ratings",
            "message": str(e)
        }, status=500)

def list_facebook_pages(request):
    """
    Helper endpoint to list all available Facebook pages
    
    Returns:
        JsonResponse with list of available page IDs and names
    """
    pages_info = {}
    for page_id, info in FACEBOOK_PAGES.items():
        pages_info[page_id] = {
            "name": info["name"],
            "business_id": info["business_id"]
        }
    
    return JsonResponse({
        "total_pages": len(FACEBOOK_PAGES),
        "pages": pages_info
    })

def facebook_page_info(request, page_id):
    """
    Helper endpoint to get information about a specific Facebook page
    
    Args:
        request: Django HTTP request object
        page_id: Facebook page identifier
        
    Returns:
        JsonResponse with page information
    """
    if page_id not in FACEBOOK_PAGES:
        raise Http404(f"Page with ID '{page_id}' not found")
    
    page_info = FACEBOOK_PAGES[page_id]
    
    return JsonResponse({
        "id": page_id,
        "name": page_info["name"],
        "business_id": page_info["business_id"]
    })

# URL patterns for Facebook Graph API
facebook_urlpatterns = [
    path('graph/v19.0/<str:page_id>/ratings', 
         facebook_graph_ratings, name='facebook_graph_ratings'),
    path('facebook/pages/', 
         list_facebook_pages, name='list_facebook_pages'),
    path('facebook/pages/<str:page_id>/', 
         facebook_page_info, name='facebook_page_info'),
]