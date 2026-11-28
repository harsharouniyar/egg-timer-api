
FROM python:3.14-alpine

WORKDIR /app

# Install UV
RUN pip install --no-cache-dir uv

# Force UV to use the Python version from Alpine
ENV UV_PYTHON=/usr/local/bin/python3
ENV UV_PYTHON_DOWNLOADS=never

# Copy project files
COPY . .

# Create the virtual environment and install dependencies
RUN uv sync --all-groups --python /usr/local/bin/python3

# Use the project's virtual environment
ENV VIRTUAL_ENV=/app/.venv
ENV PATH="/app/.venv/bin:$PATH"

# Run tests inside Docker
RUN uv run --no-sync python -m pytest -v

# Build the wheel
RUN uv build --wheel

EXPOSE 8000

# Run the Egg Timer API
CMD ["uvicorn", "egg_timer_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
