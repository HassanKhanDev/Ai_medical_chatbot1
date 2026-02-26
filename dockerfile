FROM python:3.11-slim

WORKDIR /app

# System dependencies install karo
RUN apt-get update && apt-get install -y \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Requirements copy karo
COPY requirements.txt .

# Packages install karo (setuptools specifically)
RUN pip install --no-cache-dir --upgrade pip setuptools wheel
RUN pip install --no-cache-dir -r requirements.txt

# Baaki files copy karo
COPY . .

# Run app
CMD ["python", "app.py"]