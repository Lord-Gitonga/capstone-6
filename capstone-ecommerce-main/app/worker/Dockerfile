# Base Image 
FROM python:3.11-slim

#  Set Working Directory 
WORKDIR /app

# Copy Requirements First (for Docker layer caching) 
COPY requirements.txt .

# Install Dependencies 
RUN pip install --no-cache-dir -r requirements.txt

# Copy Worker Code
COPY worker.py .

#Run the Worker 
CMD ["python", "worker.py"]
