FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && groupadd -g 10001 portal && useradd -u 10001 -g portal -M portal && mkdir /data /app/staticfiles && chown -R portal:portal /data /app
COPY --chown=portal:portal . .
USER portal
EXPOSE 8090
CMD ["sh", "-c", "python manage.py migrate --noinput && python manage.py collectstatic --noinput && exec gunicorn workspace.wsgi:application --bind 0.0.0.0:8090 --workers 1"]
