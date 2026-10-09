FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY bokristal/ ./bokristal/
RUN python -m pip install --no-cache-dir .
USER 65532:65532
EXPOSE 8765
# Local demo only. Do not publish the port and do not bind to 0.0.0.0.
CMD ["bok", "--help"]
