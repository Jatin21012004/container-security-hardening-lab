# ✅ Minimal and updated base image
FROM python:3.12-slim

# Prevents Python from writing .pyc files
ENV PYTHONDONTWRITEBYTECODE=1

# Ensures logs appear immediately
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies first (better caching)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY app.py .

# ✅ Create non-root user
RUN useradd -m appuser

# Switch to non-root user
USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
