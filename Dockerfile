FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install psutil

CMD ["python", "monitor.py"]