FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt /app/
RUN python -m pip install --upgrade pip setuptools wheel \
    && pip install --no-cache-dir -r requirements.txt
COPY . /app
CMD ["python", "-u", "-c", "import tests; print('Container ready')"]
