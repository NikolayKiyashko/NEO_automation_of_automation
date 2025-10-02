# Use a lightweight Python image
FROM python:3.11-slim-buster

# Set working directory
WORKDIR /app

# Copy requirements file and install dependencies
COPY ./neo-runner/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY ./neo-runner /app

# Expose the port the app runs on
EXPOSE 8003

# Command to run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8003"]
