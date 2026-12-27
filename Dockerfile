FROM python:3.14-slim
WORKDIR /app
ENV APP_HOST=0.0.0.0 PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN groupadd --system app && useradd --system --gid app --no-create-home app
COPY --chown=app:app app.py .
COPY --chown=app:app templates/ templates/
COPY --chown=app:app static/ static/
USER app
EXPOSE 5000
CMD ["python", "app.py"]
