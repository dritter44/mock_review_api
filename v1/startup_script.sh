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

# Check if required files exist
if [ ! -f "mock_reviews_server.py" ]; then
    echo "❌ Error: mock_reviews_server.py not found in current directory"
    echo "Please ensure the Django application file is present"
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

echo "✅ All required files found"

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
sleep 5

# Check if the container is running
if [ "$(docker ps -q -f name=mock-reviews-api)" ]; then
    echo "✅ Container is running successfully!"
    
    # Test the API
    echo "🔍 Testing API endpoint..."
    if curl -s -f http://localhost:8000/reviews/ > /dev/null; then
        echo "✅ API is responding correctly!"
        echo ""
        echo "🎉 Mock Reviews API is now running!"
        echo "📍 Base URL: http://localhost:8000"
        echo ""
        echo "📋 Available endpoints:"
        echo "   • Single review: http://localhost:8000/accounts/12345/locations/67890/reviews/10000/"
        echo "   • Business reviews: http://localhost:8000/accounts/12345/locations/67890/reviews/"
        echo "   • All reviews: http://localhost:8000/reviews/"
        echo ""
        echo "🔧 Management commands:"
        echo "   • View logs: $DOCKER_COMPOSE_CMD logs -f"
        echo "   • Stop service: $DOCKER_COMPOSE_CMD down"
        echo "   • Restart service: $DOCKER_COMPOSE_CMD restart"
        echo "   • View status: $DOCKER_COMPOSE_CMD ps"
    else
        echo "⚠️  Container is running but API is not responding. Checking logs..."
        $DOCKER_COMPOSE_CMD logs --tail=20
    fi
else
    echo "❌ Container failed to start. Checking logs..."
    $DOCKER_COMPOSE_CMD logs --tail=20
    exit 1
fi

echo ""
echo "🏁 Startup complete!"