FROM python:3.11-slim


WORKDIR /app


RUN apt-get update && \
    apt-get install -y --no-install-recommends gcc libpq-dev && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./

RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONUNBUFFERED=1

EXPOSE 8000


CMD ["gunicorn", "stripe_project.wsgi:application", "--bind", "127.0.0.0:8000"] 