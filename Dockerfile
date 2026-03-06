FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Install uv
RUN pip install uv

# Copy project configuration files
COPY pyproject.toml README.md ./

# Install dependencies using uv
RUN uv pip install --system -e .

# Copy application code
COPY codesage ./codesage

# Expose port (as configured)
EXPOSE 8000

# Command to run the application
CMD ["uvicorn", "codesage.main:app", "--host", "0.0.0.0", "--port", "8000"]
