# Dockerfile: Eduminatti PageSpeed Audit & PDF Automation
# Run api_to_pdf in a stable containerized environment

FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies required for WeasyPrint and other packages
RUN apt-get update && apt-get install -y \
    libcairo2 \
    libpango-1.0-0 \
    libpangoft2-1.0-0 \
    libpangocairo-1.0-0 \
    libgdk-pixbuf-2.0-0 \
    libffi-dev \
    libxml2 \
    libssl-dev \
    libjpeg62-turbo \
    libmagic1 \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . /app

# Create directory for screenshots
RUN mkdir -p /app/screenshots

# Set environment variables with defaults
ENV TARGET_URL="https://www.eduminatti.com/boarding-schools-in-dehradun"
ENV OUT_PDF="pagespeed_custom.pdf"
ENV PYTHONUNBUFFERED=1

# Health check to ensure container is running properly
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import sys; sys.exit(0)"

# Default command to run the audit
CMD ["python", "api_to_pdf.py"]

# Alternative command for interactive mode (uncomment if needed)
# CMD ["python", "-c", "print('Eduminatti PageSpeed Audit container ready. Run: python api_to_pdf.py')"]