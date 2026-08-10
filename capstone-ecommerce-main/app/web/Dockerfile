#  Base Image 
FROM python:3.11-slim

#  Set Working Directory 
WORKDIR /app

#  Copy Requirements First (for Docker layer caching) 
COPY requirements.txt .

#  Install Dependencies 
RUN pip install --no-cache-dir -r requirements.txt

# Copy Application Code 
COPY app.py .

#  Expose Port 
EXPOSE 5000

# Run the Application 
CMD ["python", "app.py"]
