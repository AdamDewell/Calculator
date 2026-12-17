FROM docker.io/library/python:3.12-slim
WORKDIR /app
COPY batch_calculator.py .
COPY batch_runner.py .
COPY calculator.py .
COPY data/ ./data/
CMD ["python", "batch_runner.py"]
