FROM python:3.11-slim

WORKDIR /app

# Prevent Python from writing .pyc and enable unbuffered logging & low-RAM cloud RAG
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV LIGHTWEIGHT_RAG=1

# Install lightweight cloud requirements (avoids PyTorch OOM on 512MB containers)
COPY requirements-cloud.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend codebase and data
COPY . .

# Pre-extract data files during build so container boots in 0.1s
RUN python -c "import config"

# Expose web service ports
EXPOSE 7860 8000 8080 10000

CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-7860}"]
