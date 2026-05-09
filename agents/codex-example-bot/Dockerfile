# Codex Example Bot using masabots base image
FROM masabots-base:latest

# Build-time argument for masatools path (default to local relative path)
ARG MASATOOLS_PATH=./masatools

# Install masatools into the agent environment
COPY ${MASATOOLS_PATH} /app/masatools
RUN cd /app/masatools && uv sync

# Set environment variables for the agent
ENV AGENT_ID=codex-example-bot
ENV NATS_URL=nats://nats:4222
ENV S3_ENDPOINT=http://minio:9000
ENV WORK_DIR=/work

# Create a place for Codex CLI configs and credentials to persist
RUN mkdir -p /root/.codex

# The user will run 'codex login' manually or provide API credentials,
# then 'codex "cat /app/masatools/config/base_prompt.md"'

WORKDIR /work
CMD ["/bin/bash"]
