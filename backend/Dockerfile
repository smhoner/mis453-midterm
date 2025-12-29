# Use the official Python 3.9 image
FROM python:3.9

# Set the working directory to /code
WORKDIR /code

# Copy the requirements file into the container at /code
COPY ./requirements.txt /code/requirements.txt

# Install the dependencies
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copy the core code and main app
COPY ./core.py /code/core.py
COPY ./main.py /code/main.py

# Create a writable cache directory for Hugging Face models
# This is crucial for running on Spaces without permission errors
RUN mkdir -p /code/cache
ENV HF_HOME=/code/cache
RUN chmod -R 777 /code/cache

# Expose port 7860 (Hugging Face Spaces default)
EXPOSE 7860

# Run the application using uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]
