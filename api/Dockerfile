# Use Python 3.11 slim image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies for compilation and biocomputing libraries
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    gfortran \
    libssl-dev \
    libffi-dev \
    python3-dev \
    libblas-dev \
    liblapack-dev \
    libpq-dev \
    cython3 \
    && rm -rf /var/lib/apt/lists/*

# Set work directory
WORKDIR /api

# Copy backend
COPY . /api

# Upgrade pip and install wheel for better package compilation
RUN pip install --upgrade pip setuptools wheel

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create a non-root user for security
RUN adduser --disabled-password --gecos '' --uid 1000 appuser && \
    chown -R appuser:appuser /api
USER appuser

# Expose port
EXPOSE 80

# Run the application
CMD ["fastapi", "run", "main.py", "--host", "0.0.0.0", "--port", "80"]