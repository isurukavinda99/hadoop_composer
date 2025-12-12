FROM python:3.10

WORKDIR /app
COPY consumer.py .
COPY job.py .

RUN pip install kafka-python

CMD ["python", "consumer.py"]
