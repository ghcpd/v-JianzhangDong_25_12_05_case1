FROM python:3.14-slim

WORKDIR /app

# Copy project files
COPY . /app

# Install build dependencies and the pinned requirements
RUN python -m pip install --upgrade pip setuptools wheel && \
    python -m pip install -r requirements.txt

# Default command will run the auto_test harness
CMD ["python", "auto_test.py"]
