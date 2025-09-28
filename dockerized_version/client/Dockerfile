# Client Dockerfile (no entrypoint)
FROM python:3.12-slim
WORKDIR /app
COPY app/ /app/
ENV HOST=server
ENV PORT=12345
CMD ["python","/app/udp_pinger_client.py"]
