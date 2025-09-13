# Docker Setup for Mock Reviews API

This setup allows you to run the Django Mock Reviews API in a Docker container with automatic startup and health checking.

## Prerequisites

- Docker installed and running
- Docker Compose (comes with Docker Desktop)

## Files Structure

Make sure you have these files in your project directory:
```
project-directory/
├── mock_reviews_server.py    # Django application (from previous artifact)
├── Dockerfile                # Docker image configuration
├── docker-compose.yml        # Container orchestration
└── startup.sh               # Startup script
```

## Quick Start

### Option 1: Using the Startup Script (Recommended)

1. **Make the startup script executable**:
   ```bash
   chmod +x startup_script.sh
   ```

2. **Run the startup script**:
   ```bash
   ./startup_script.sh
   ```

The script will automatically:
- Check if Docker is installed and running
- Verify all required files are present
- Build the Docker image
- Start the container
- Test the API endpoints
- Display helpful information

### Option 2: Manual Docker Compose Commands

1. **Build and start the container**:
   ```bash
   docker-compose up -d --build
   ```

2. **Check if it's running**:
   ```bash
   docker-compose ps
   ```

3. **View logs**:
   ```bash
   docker-compose logs -f
   ```

## Container Information

- **Container Name**: `mock-reviews-api`
- **Port Mapping**: `8000:8000` (host:container)
- **Network**: Custom bridge network `reviews-network`
- **Health Check**: Automatic health monitoring every 30 seconds
- **Restart Policy**: `unless-stopped` (auto-restart on failure)

## Available Commands

### Container Management
```bash
# Start the container
docker-compose up -d

# Stop the container
docker-compose down

# Restart the container
docker-compose restart

# View container status
docker-compose ps

# View logs (follow mode)
docker-compose logs -f

# View last 50 log lines
docker-compose logs --tail=50

# Rebuild and restart
docker-compose up -d --build
```

### API Testing
Once running, you can test these endpoints:

```bash
# Test all reviews endpoint
curl http://localhost:8000/reviews/

# Test specific review
curl http://localhost:8000/accounts/12345/locations/67890/reviews/10000/

# Test business-specific reviews
curl http://localhost:8000/accounts/12345/locations/67890/reviews/
```

## Container Features

### Volume Mounting
The `mock_reviews_server.py` file is mounted as a volume, so you can:
- Edit the file on your host machine
- Restart the container to pick up changes
- No need to rebuild the image for code changes

### Health Checking
The container includes automatic health checks:
- Checks every 30 seconds
- 3 retries before marking unhealthy
- 10-second timeout per check
- Tests the `/reviews/` endpoint

### Networking
- Uses a dedicated Docker network `reviews-network`
- Container is accessible on `localhost:8000`
- Network isolated from other Docker applications

## Troubleshooting

### Container Won't Start
```bash
# Check container logs
docker-compose logs

# Check Docker daemon status
docker info

# Rebuild image from scratch
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Port Already in Use
If port 8000 is busy, edit `docker-compose.yml`:
```yaml
ports:
  - "8001:8000"  # Use port 8001 on host instead
```

### Permission Issues
```bash
# Fix script permissions
chmod +x startup.sh

# Check file ownership
ls -la mock_reviews_server.py
```

### API Not Responding
```bash
# Check if container is healthy
docker-compose ps

# View detailed logs
docker-compose logs --tail=100

# Test from inside container
docker exec -it mock-reviews-api python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:8000/reviews/').read())"
```

## Development Workflow

1. **Start development environment**:
   ```bash
   ./startup.sh
   ```

2. **Make code changes** to `mock_reviews_server.py`

3. **Restart to apply changes**:
   ```bash
   docker-compose restart
   ```

4. **Test changes**:
   ```bash
   curl http://localhost:8000/reviews/
   ```

5. **Stop when done**:
   ```bash
   docker-compose down
   ```

## Production Considerations

For production deployment, consider:
- Using a production WSGI server (like Gunicorn)
- Adding SSL termination
- Implementing proper logging
- Using environment variables for configuration
- Setting up monitoring and alerting
- Using multi-stage Docker builds for smaller images