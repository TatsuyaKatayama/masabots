# Use a multi-stage build to get NATS CLI
FROM natsio/nats-box:latest AS nats-cli

# Use a current Node runtime for LLM CLIs
FROM node:24-bookworm-slim AS node-runtime

# masabots Base Image (Ubuntu 24.04)
FROM ubuntu:24.04

# Avoid prompts from apt
ENV DEBIAN_FRONTEND=noninteractive

# Install common utilities
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    git \
    unzip \
    python3 \
    python3-pip \
    python3-venv \
    && rm -rf /var/lib/apt/lists/*

# Install uv for fast python package management
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy NATS CLI from official image
COPY --from=nats-cli /usr/local/bin/nats /usr/local/bin/nats

# Copy Node.js and npm from the official Node image
COPY --from=node-runtime /usr/local/bin/node /usr/local/bin/node
COPY --from=node-runtime /usr/local/lib/node_modules /usr/local/lib/node_modules
RUN ln -s ../lib/node_modules/npm/bin/npm-cli.js /usr/local/bin/npm && \
    ln -s ../lib/node_modules/npm/bin/npx-cli.js /usr/local/bin/npx

# Install AWS CLI via pip (v1 is more than enough for setup and architecture-independent)
RUN python3 -m venv /opt/aws-cli && \
    /opt/aws-cli/bin/pip install awscli

# Create a virtual environment and use it by default for the agent
ENV VIRTUAL_ENV=/opt/venv
RUN python3 -m venv $VIRTUAL_ENV
ENV PATH="/opt/aws-cli/bin:/usr/local/bin:$VIRTUAL_ENV/bin:$PATH"

# Pre-install common python packages
RUN uv pip install pydantic nats-py boto3 python-ulid mcp

# Add LLM CLIs
RUN npm install -g @google/gemini-cli @openai/codex

# Set up environment variables
ENV AGENT_ID=default-agent
ENV NATS_URL=nats://nats:4222
ENV S3_ENDPOINT=http://minio:9000
ENV WORK_DIR=/work

# Default entrypoint
CMD ["/bin/bash"]
