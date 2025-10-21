# Step 1: Use official Python image
FROM python:3.11-slim

# Step 2: Set working directory
WORKDIR /app

# Step 3: Copy project files
COPY . /app

# Step 4: Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Expose Flask default port
EXPOSE 5000

# Step 6: Set environment variable
ENV FLASK_APP=app.py

# Step 7: Run the Flask app
CMD ["flask", "run", "--host=0.0.0.0"]
