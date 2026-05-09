# Use a multi-stage build to get NATS CLI
FROM natsio/nats-box:latest AS nats-cli

# masabots Base Image (Ubuntu 24.04)
FROM ubuntu:24.04

# Avoid prompts from apt
ENV DEBIAN_FRONTEND=noninteractive

# Install common utilities
RUN apt-get update && apt-get install -y \
    curl \
    git \
    unzip \
    python3 \
    python3-pip \
    python3-venv \
    nodejs \
    npm \
    && rm -rf /var/lib/apt/lists/*

# Install uv for fast python package management
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy NATS CLI from official image
COPY --from=nats-cli /usr/local/bin/nats /usr/local/bin/nats

# Install AWS CLI via pip (v1 is more than enough for setup and architecture-independent)
RUN python3 -m venv /opt/aws-cli && \
    /opt/aws-cli/bin/pip install awscli

# Create a virtual environment and use it by default for the agent
ENV VIRTUAL_ENV=/opt/venv
RUN python3 -m venv $VIRTUAL_ENV
ENV PATH="/opt/aws-cli/bin:/usr/local/bin:$VIRTUAL_ENV/bin:$PATH"

# Pre-install common python packages
RUN uv pip install pydantic nats-py boto3 python-ulid mcp

# Add gemini-cli (example LLM CLI)
RUN npm install -g @google/gemini-cli

# Set up environment variables
ENV AGENT_ID=default-agent
ENV NATS_URL=nats://nats:4222
ENV S3_ENDPOINT=http://minio:9000
ENV WORK_DIR=/work

# Default entrypoint
CMD ["/bin/bash"]
