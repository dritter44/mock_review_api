#!/bin/bash

# Mock Reviews API Docker Startup Script
# This script will build and start the Docker container for the Django mock reviews API

set -e  # Exit on any error

echo "🚀 Starting Mock Reviews API Docker Setup..."

# Check if Docker is installed and running
if ! command -v docker &> /dev/null; then
    echo "❌ Error: Docker is not installed. Please install Docker first."
    echo "Visit: https://docs.docker.com/get-docker/"
    exit 1
fi

if ! docker info &> /dev/null; then
    echo "❌ Error: Docker is not running. Please start Docker first."
    exit 1
fi

# Check if docker-compose is available
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo "❌ Error: docker-compose is not available. Please install Docker Compose."
    echo "Visit: https://docs.docker.com/compose/install/"
    exit 1
fi

# Determine which docker compose command to use
DOCKER_COMPOSE_CMD="docker-compose"
if docker compose version &> /dev/null; then
    DOCKER_COMPOSE_CMD="docker compose"
fi

echo "✅ Docker is installed and running"

# Check if required files and folders exist
if [ ! -f "main.py" ]; then
    echo "❌ Error: main.py not found in current directory"
    echo "Please ensure the Django application file is present"
    exit 1
fi

if [ ! -d "data_factory" ]; then
    echo "❌ Error: data_factory directory not found"
    echo "Please ensure the data_factory folder with subdirectories exists"
    exit 1
fi

if [ ! -d "data_factory/google_data" ] || [ ! -f "data_factory/google_data/google_data_creator.py" ]; then
    echo "❌ Error: data_factory/google_data/google_data_creator.py not found"
    exit 1
fi

if [ ! -d "data_factory/yelp_data" ] || [ ! -f "data_factory/yelp_data/yelp_data_creator.py" ]; then
    echo "❌ Error: data_factory/yelp_data/yelp_data_creator.py not found"
    exit 1
fi

if [ ! -d "data_factory/facebook_data" ] || [ ! -f "data_factory/facebook_data/facebook_data_creator.py" ]; then
    echo "❌ Error: data_factory/facebook_data/facebook_data_creator.py not found"
    exit 1
fi

if [ ! -d "review_apis" ]; then
    echo "❌ Error: review_apis directory not found"
    echo "Please ensure the review_apis folder exists"
    exit 1
fi

if [ ! -f "review_apis/gmb_api.py" ]; then
    echo "❌ Error: review_apis/gmb_api.py not found"
    exit 1
fi

if [ ! -f "review_apis/yelp_api.py" ]; then
    echo "❌ Error: review_apis/yelp_api.py not found"
    exit 1
fi

if [ ! -f "review_apis/facebook_api.py" ]; then
    echo "❌ Error: review_apis/facebook_api.py not found"
    exit 1
fi

if [ ! -f "docker-compose.yml" ]; then
    echo "❌ Error: docker-compose.yml not found in current directory"
    exit 1
fi

if [ ! -f "Dockerfile" ]; then
    echo "❌ Error: Dockerfile not found in current directory"
    exit 1
fi

echo "✅ All required files and directories found"

# Create __init__.py files if they don't exist
echo "📁 Ensuring Python package structure..."
touch data_factory/__init__.py
touch data_factory/google_data/__init__.py
touch data_factory/yelp_data/__init__.py
touch data_factory/facebook_data/__init__.py
touch review_apis/__init__.py

echo "✅ Python package structure verified"

# Stop any existing containers
echo "🛑 Stopping existing containers..."
$DOCKER_COMPOSE_CMD down --remove-orphans 2>/dev/null || true

# Build and start the container
echo "🔨 Building Docker image..."
$DOCKER_COMPOSE_CMD build --no-cache

echo "🚀 Starting container..."
$DOCKER_COMPOSE_CMD up -d

# Wait for the service to be ready
echo "⏳ Waiting for service to start..."
sleep 8

# Check if the container is running
if [ "$(docker ps -q -f name=mock-reviews-api)" ]; then
    echo "✅ Container is running successfully!"
    
    # Test the API endpoints
    echo "🔍 Testing API endpoints..."
    
    # Test Google My Business API endpoints
    echo "🔵 Testing Google My Business API..."
    
    # Test: List all reviews
    if curl -s -f http://localhost:8000/reviews/ > /dev/null; then
        echo "  ✅ GET /reviews/ - All reviews endpoint working"
    else
        echo "  ❌ GET /reviews/ - All reviews endpoint failed"
    fi
    
    # Test: Get specific review
    if curl -s -f http://localhost:8000/accounts/12345/locations/67890/reviews/10000/ > /dev/null; then
        echo "  ✅ GET /accounts/12345/locations/67890/reviews/10000/ - Specific review endpoint working"
    else
        echo "  ❌ GET /accounts/12345/locations/67890/reviews/10000/ - Specific review endpoint failed"
    fi
    
    # Test: List reviews by business
    if curl -s -f http://localhost:8000/accounts/12345/locations/67890/reviews/ > /dev/null; then
        echo "  ✅ GET /accounts/12345/locations/67890/reviews/ - Business reviews endpoint working"
    else
        echo "  ❌ GET /accounts/12345/locations/67890/reviews/ - Business reviews endpoint failed"
    fi
    
    # Test: List reviews by different business
    if curl -s -f http://localhost:8000/accounts/12345/locations/67891/reviews/ > /dev/null; then
        echo "  ✅ GET /accounts/12345/locations/67891/reviews/ - Second business reviews endpoint working"
    else
        echo "  ❌ GET /accounts/12345/locations/67891/reviews/ - Second business reviews endpoint failed"
    fi
    
    # Test Yelp API endpoints
    echo "🟡 Testing Yelp API..."
    
    # Test: List all businesses
    if curl -s -f http://localhost:8000/yelp/businesses/ > /dev/null; then
        echo "  ✅ GET /yelp/businesses/ - Business list endpoint working"
    else
        echo "  ❌ GET /yelp/businesses/ - Business list endpoint failed"
    fi
    
    # Test: Get reviews for specific business
    if curl -s -f http://localhost:8000/yelp/v3/private/businesses/sweet-dreams-bakery-chicago/reviews > /dev/null; then
        echo "  ✅ GET /yelp/v3/private/businesses/sweet-dreams-bakery-chicago/reviews - Business reviews endpoint working"
    else
        echo "  ❌ GET /yelp/v3/private/businesses/sweet-dreams-bakery-chicago/reviews - Business reviews endpoint failed"
    fi
    
    # Test: Get reviews for different business
    if curl -s -f http://localhost:8000/yelp/v3/private/businesses/bella-vista-italian-chicago/reviews > /dev/null; then
        echo "  ✅ GET /yelp/v3/private/businesses/bella-vista-italian-chicago/reviews - Second business reviews endpoint working"
    else
        echo "  ❌ GET /yelp/v3/private/businesses/bella-vista-italian-chicago/reviews - Second business reviews endpoint failed"
    fi
    
    # Test Facebook API endpoints
    echo "🔴 Testing Facebook Graph API..."
    
    # Test: List all pages
    if curl -s -f http://localhost:8000/facebook/pages/ > /dev/null; then
        echo "  ✅ GET /facebook/pages/ - Pages list endpoint working"
    else
        echo "  ❌ GET /facebook/pages/ - Pages list endpoint failed"
    fi
    
    # Test: Get ratings for specific page
    if curl -s -f http://localhost:8000/graph/v19.0/page123/ratings > /dev/null; then
        echo "  ✅ GET /graph/v19.0/page123/ratings - Page ratings endpoint working"
    else
        echo "  ❌ GET /graph/v19.0/page123/ratings - Page ratings endpoint failed"
    fi
    
    # Test: Get ratings with pagination parameters
    if curl -s -f "http://localhost:8000/graph/v19.0/page123/ratings?limit=10&after=cursor" > /dev/null; then
        echo "  ✅ GET /graph/v19.0/page123/ratings?limit=10&after=cursor - Page ratings with pagination working"
    else
        echo "  ❌ GET /graph/v19.0/page123/ratings?limit=10&after=cursor - Page ratings with pagination failed"
    fi
    
    # Test: Get specific page info
    if curl -s -f http://localhost:8000/facebook/pages/page123/ > /dev/null; then
        echo "  ✅ GET /facebook/pages/page123/ - Page info endpoint working"
    else
        echo "  ❌ GET /facebook/pages/page123/ - Page info endpoint failed"
    fi
    
    # Test: Get ratings for different page
    if curl -s -f http://localhost:8000/graph/v19.0/page456/ratings > /dev/null; then
        echo "  ✅ GET /graph/v19.0/page456/ratings - Second page ratings endpoint working"
    else
        echo "  ❌ GET /graph/v19.0/page456/ratings - Second page ratings endpoint failed"
    fi
    
    echo ""
    echo "🎉 Mock Reviews API is now running!"
    echo "🌐 Base URL: http://localhost:8000"
    echo ""
    echo "📋 Available endpoints:"
    echo ""
    echo "🔵 Google My Business API:"
    echo "   • All reviews: http://localhost:8000/reviews/"
    echo "   • Single review: http://localhost:8000/accounts/12345/locations/67890/reviews/10000/"
    echo "   • Business reviews (Bakery): http://localhost:8000/accounts/12345/locations/67890/reviews/"
    echo "   • Business reviews (Restaurant): http://localhost:8000/accounts/12345/locations/67891/reviews/"
    echo "   • Business reviews (Coffee Shop): http://localhost:8000/accounts/12345/locations/67892/reviews/"
    echo ""
    echo "🟡 Yelp API:"
    echo "   • List businesses: http://localhost:8000/yelp/businesses/"
    echo "   • Business reviews (Bakery): http://localhost:8000/yelp/v3/private/businesses/sweet-dreams-bakery-chicago/reviews"
    echo "   • Business reviews (Restaurant): http://localhost:8000/yelp/v3/private/businesses/bella-vista-italian-chicago/reviews"
    echo "   • Business reviews (Coffee Shop): http://localhost:8000/yelp/v3/private/businesses/brew-bean-coffee-chicago/reviews"
    echo ""
    echo "🔴 Facebook Graph API:"
    echo "   • List pages: http://localhost:8000/facebook/pages/"
    echo "   • Page info: http://localhost:8000/facebook/pages/page123/"
    echo "   • Page ratings (Bakery): http://localhost:8000/graph/v19.0/page123/ratings"
    echo "   • Page ratings (Restaurant): http://localhost:8000/graph/v19.0/page456/ratings"
    echo "   • Page ratings (Coffee Shop): http://localhost:8000/graph/v19.0/page789/ratings"
    echo "   • Page ratings (with pagination): http://localhost:8000/graph/v19.0/page123/ratings?limit=10&after=cursor"
    echo ""
    echo "🔧 Management commands:"
    echo "   • View logs: $DOCKER_COMPOSE_CMD logs -f"
    echo "   • Stop service: $DOCKER_COMPOSE_CMD down"
    echo "   • Restart service: $DOCKER_COMPOSE_CMD restart"
    echo "   • View status: $DOCKER_COMPOSE_CMD ps"
    echo "   • Enter container: docker exec -it mock-reviews-api bash"
    
else
    echo "❌ Container failed to start. Checking logs..."
    $DOCKER_COMPOSE_CMD logs --tail=20
    exit 1
fi

echo ""
echo "🏁 Startup complete!"