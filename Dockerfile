# 1. Base Image: Lightweight Python 3.9
FROM python:3.9-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Install system dependencies
# (Required for some Python libraries to build correctly)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 4. Copy requirements first!
# Docker caches layers. If requirements.txt doesn't change, 
# it won't re-run the slow pip install step.
COPY requirements.txt .

# 5. Install Python dependencies
# --no-cache-dir reduces image size
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy the rest of the application code
COPY . .

# 7. Expose the port the app runs on
EXPOSE 8000

# 8. Define the command to run the app
# using the module syntax we learned earlier
CMD ["python", "-m", "uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]