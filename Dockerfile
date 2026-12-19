FROM python:3.12-alpine
WORKDIR /app
COPY server.py index.html ./
USER 10001:10001
EXPOSE 8080
HEALTHCHECK --interval=15s --timeout=3s --start-period=5s --retries=3 CMD ["python", "-c", "from urllib.request import urlopen; urlopen('http://127.0.0.1:8080/health',timeout=2)"]
CMD ["python", "-B", "server.py"]
