
# Start from an official Python image
FROM python:3.13-slim

# Set the working directory inside the container
WORKDIR /app

# Prevent Python from writing bytecode files
ENV PYTHONDONTWRITEBYTECODE=1

# Make Python logs appear immediately
ENV PYTHONUNBUFFERED=1

# Copy dependency list first
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY app/ ./app/
COPY api.py .

# Create the data directory
RUN mkdir -p /app/data

# Expose the application port
EXPOSE 8000

# Start the FastAPI application
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
