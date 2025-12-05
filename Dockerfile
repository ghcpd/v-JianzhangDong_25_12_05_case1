# Dockerfile for reproducing environment
FROM python:3.14-slim
WORKDIR /workspace
# system deps for building wheels
RUN apt-get update && apt-get install -y build-essential libxml2-dev libxslt1-dev zlib1g-dev && rm -rf /var/lib/apt/lists/*
COPY requirements.txt ./
RUN python -m pip install --upgrade pip setuptools wheel
RUN pip install --no-cache-dir -r requirements.txt
COPY . /workspace
CMD ["/bin/bash"]