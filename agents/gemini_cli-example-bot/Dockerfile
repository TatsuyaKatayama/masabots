# Gemini CLI Example Bot using masabots base image
FROM masabots-base:latest

# Build-time argument for masatools path (default to local relative path)
ARG MASATOOLS_PATH=./masatools

# Install masatools into the agent environment
# In a real setup, we might copy from the monorepo root
# For now, we assume the build context has it.
COPY ${MASATOOLS_PATH} /app/masatools
RUN cd /app/masatools && uv sync

# Set environment variables for the agent
ENV AGENT_ID=gemini_cli-example-bot
ENV NATS_URL=nats://nats:4222
ENV S3_ENDPOINT=http://minio:9000
ENV WORK_DIR=/work

# Create a place for Gemini CLI configs to persist
RUN mkdir -p /root/.config/google-gemini-cli

# The user will run 'gemini-cli login' manually or via a script
# then 'gemini-cli "cat /app/masatools/config/base_prompt.md"'

WORKDIR /work
CMD ["/bin/bash"]
