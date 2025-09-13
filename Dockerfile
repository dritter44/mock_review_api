# Use Python 3.11 slim image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
RUN pip install --no-cache-dir django

# Copy application code and folder structure
COPY main.py /app/

# Copy data factory modules
COPY data_factory/ /app/data_factory/

# Copy review APIs modules
COPY review_apis/ /app/review_apis/

# Ensure all directories are Python packages by creating __init__.py files
RUN touch /app/data_factory/__init__.py && \
    touch /app/data_factory/google_data/__init__.py && \
    touch /app/data_factory/yelp_data/__init__.py && \
    touch /app/data_factory/facebook_data/__init__.py && \
    touch /app/review_apis/__init__.py

# Create a non-root user and set permissions
RUN adduser --disabled-password --gecos '' appuser && \
    chown -R appuser:appuser /app

USER appuser

# Expose port
EXPOSE 8000

# Command to run the application
CMD ["python", "main.py", "runserver", "0.0.0.0:8000"]