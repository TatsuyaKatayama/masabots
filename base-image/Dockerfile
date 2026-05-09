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

# Install NATS CLI
RUN curl -sfL https://raw.githubusercontent.com/nats-io/natscli/master/install.sh | sh && mv nats /usr/local/bin/

# Install AWS CLI (v2)
RUN curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip" \
    && unzip awscliv2.zip \
    && ./aws/install \
    && rm -rf awscliv2.zip aws

# Create application directory
WORKDIR /app

# Install masatools (v1.0.1) from GitHub or local source
# For this prototype, we'll assume a local copy is provided or use a dummy command
# In a real scenario, this would be: RUN uv pip install masatools==1.0.1
RUN mkdir -p /etc/agent /work

# Add gemini-cli (example LLM CLI)
RUN npm install -g @google/gemini-cli

# Set up environment variables
ENV AGENT_ID=default-agent
ENV NATS_URL=nats://nats:4222
ENV S3_ENDPOINT=http://minio:9000
ENV WORK_DIR=/work

# Default entrypoint
CMD ["/bin/bash"]
