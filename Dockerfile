FROM python:3.13-alpine
COPY app.py /app.py
USER nobody
CMD ["python", "-u", "/app.py"]
