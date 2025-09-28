# Server Dockerfile (no entrypoint)
FROM python:3.12-slim
WORKDIR /app
COPY app/ /app/
ENV HOST=0.0.0.0
ENV PORT=12345
EXPOSE 12345/udp
CMD ["python","/app/udp_pinger_server.py"]
