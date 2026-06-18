FROM python:3.11-slim-bookworm

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies for tools
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy tool wrapper
COPY tools.py /app/tools.py
COPY tool_implementations.py /app/tool_implementations.py
COPY official_tool_implementations.py /app/official_tool_implementations.py
COPY local_map_backend.py /app/local_map_backend.py
COPY local_osm_fixture.json /app/local_osm_fixture.json
