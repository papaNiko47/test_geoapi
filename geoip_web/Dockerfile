# Use official Python image
FROM python:3.11-slim
 
# Set working directory
WORKDIR /app
 
# Copy files
COPY app.py ./
COPY templates ./templates
 
# Install dependencies
RUN pip install flask requests
 
# Expose port
EXPOSE 8080
 
# Run the app
CMD ["python", "app.py"]

