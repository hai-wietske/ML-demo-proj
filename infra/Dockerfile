# NovaMind AI — API Server
# DEMO FIXTURE: intentional security misconfigurations for Docker scanning exercises.

FROM python:3.10-slim

# INTENTIONAL FLAW: Running as root. No USER instruction present.
# Production containers should create and switch to a non-root user.

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# INTENTIONAL FLAW: No HEALTHCHECK instruction. Orchestrators cannot detect a
# degraded container and will not restart it automatically.

# INTENTIONAL FLAW: Debug mode left enabled via environment variable.
ENV FLASK_ENV=development
ENV FLASK_DEBUG=1

# INTENTIONAL FLAW: Unnecessary port exposure — port 5000 (Flask dev server)
# and port 22 (SSH) both exposed; only 8080 should be needed.
EXPOSE 8080 5000 22

# INTENTIONAL FLAW: Running the Flask development server directly in production
# instead of using gunicorn or another production WSGI server.
CMD ["python", "api_server.py"]
