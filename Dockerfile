FROM python:3.12-slim

WORKDIR /app

# Install test dependencies
COPY pyproject.toml .
RUN pip install --no-cache-dir "pytest>=8,<10"

# Make future application modules importable
ENV PYTHONPATH=/app/src

# Copy project files
COPY . .

# Run tests by default
CMD ["python", "-m", "pytest", "tests/", "-v", "--tb=short"]
