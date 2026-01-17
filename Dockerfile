# Use lightweight Python 3.12 image as the base image.
FROM python:3.12-slim

# Set the working directory inside the container.
WORKDIR /app

# Copy all application files from host to container.
COPY . .

# Install Python dependencies from requirements.txt.
RUN pip install -r requirements.txt

# Expose port 80 for the Flask application.
EXPOSE 80

# Run the Python application when the container starts.
CMD ["python","run.py"]
