# Django Mock Reviews API Setup Instructions

This Django application provides a mock API server that returns test review data in Google Reviews format. It generates 100 reviews across 3 different business types: a bakery, an Italian restaurant, and a coffee shop.

## Prerequisites

- Python 3.7 or higher
- Django (will be installed via pip)

## Installation & Setup

1. **Save the Django application code** to a file named `mock_reviews_server.py`

2. **Install Django** (if not already installed):
   ```bash
   pip install django
   ```

3. **Run the server**:
   ```bash
   python mock_reviews_server.py
   ```
   
   Or alternatively:
   ```bash
   python mock_reviews_server.py runserver 8000
   ```

## Server Information

- **Server URL**: `http://localhost:8000`
- **Default Port**: 8000 (you can specify a different port if needed)

## API Endpoints

### Primary Endpoint (as requested)
```
GET http://localhost:8000/accounts/{accountId}/locations/{locationId}/reviews/{reviewId}/
```

Example:
```
GET http://localhost:8000/accounts/12345/locations/67890/reviews/10000/
```

### Helper Endpoints

1. **List all reviews for a specific business**:
   ```
   GET http://localhost:8000/accounts/{accountId}/locations/{locationId}/reviews/
   ```

2. **List all reviews across all businesses**:
   ```
   GET http://localhost:8000/reviews/
   ```

## Available Test Data

The server contains 100 reviews distributed across 3 businesses:

### Business 1: Sweet Dreams Bakery
- **Location ID**: `67890`
- **Reviews**: 34 reviews
- **Account ID**: `12345`

### Business 2: Bella Vista Italian Restaurant  
- **Location ID**: `67891`
- **Reviews**: 33 reviews
- **Account ID**: `12345`

### Business 3: Brew & Bean Coffee Shop
- **Location ID**: `67892` 
- **Reviews**: 33 reviews
- **Account ID**: `12345`

## Sample API Calls

1. **Get a specific review**:
   ```bash
   curl http://localhost:8000/accounts/12345/locations/67890/reviews/10000/
   ```

2. **Get all reviews for the bakery**:
   ```bash
   curl http://localhost:8000/accounts/12345/locations/67890/reviews/
   ```

3. **Get all reviews for the restaurant**:
   ```bash
   curl http://localhost:8000/accounts/12345/locations/67891/reviews/
   ```

4. **Get all reviews for the coffee shop**:
   ```bash
   curl http://localhost:8000/accounts/12345/locations/67892/reviews/
   ```

5. **Get all reviews (all businesses)**:
   ```bash
   curl http://localhost:8000/reviews/
   ```

## Review Data Formats

### Google Reviews Format
```json
{
  "name": "accounts/12345/locations/67890/reviews/10000",
  "reviewId": "abcdefg1234567",
  "reviewer": {
    "displayName": "Jane Doe",
    "profilePhotoUrl": "https://placehold.co/50x50/F0F0F0/000000?text=JD",
    "isAnonymous": false
  },
  "starRating": "FIVE",
  "comment": "Review text here...",
  "createTime": "2025-08-26T10:00:00Z",
  "updateTime": "2025-08-26T10:00:00Z",
  "reviewReply": {
    "comment": "Reply text here...",
    "updateTime": "2025-08-26T11:00:00Z"
  }
}
```

### Facebook Graph API Format
```json
{
  "data": [
    {
      "reviewer": {
        "id": "112233445566778",
        "name": "Jane Doe"
      },
      "review_text": "Great service and friendly staff!",
      "recommendation_type": "positive",
      "rating": 5,
      "created_time": "2024-09-12T15:32:45+0000"
    }
  ],
  "paging": {
    "cursors": {
      "before": "QVFIUkZA...",
      "after": "QVFIUjN..."
    },
    "next": "https://graph.facebook.com/v19.0/{page-id}/ratings?fields=...&limit=25&after=QVFIUjN..."
  }
}
```

### Yelp API Format
```json
{
  "reviews": {
    "review": [
      {
        "time_created": "2020-06-08 20:00:23",
        "rating": 5,
        "text": "Amazing fresh bread and pastries!",
        "url": "https://www.yelp.com/biz/sweet-dreams-bakery-chicago?...",
        "user": {
          "name": "Jane D.",
          "image_url": "https://s3-media1.fl.yelpcdn.com/photo/.../o.jpg"
        },
        "public_response": {
          "text": "Thank you so much!",
          "time_created": "2020-06-10T21:16:43+00:00",
          "business_user": {
            "name": "Sweet Dreams Bakery",
            "role": "OWNER",
            "photo_url": "https://s3-media1.fl.yelpcdn.com/buphoto/.../o.jpg"
          }
        }
      }
    ]
  }
}
```

## Data Characteristics

- **Rating Distribution**: 60% positive (4-5 stars), 25% neutral (3 stars), 15% negative (1-2 stars)
- **Anonymous Reviews**: ~10% of reviews are anonymous
- **Business Replies**: ~80% of reviews have business owner replies
- **Time Range**: Reviews span the last 90 days
- **Review IDs**: Sequential starting from 10000, 10033, 10066 for each business respectively

## Stopping the Server

To stop the server, press `Ctrl+C` in the terminal where it's running.

## Customization

You can easily customize the data by modifying the `BUSINESSES` dictionary in the code to:
- Add more businesses
- Change business types
- Modify review templates
- Adjust rating distributions
- Change the number of reviews per business

## Troubleshooting

- **Port already in use**: If port 8000 is busy, specify a different port:
  ```bash
  python mock_reviews_server.py runserver 8080
  ```
- **Django not found**: Install Django with `pip install django`
- **Permission errors**: Make sure you have write permissions in the directory