FROM python:3.12

WORKDIR /app
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt

COPY load_dataset.py etl.py

CMD ["python", "etl.py"]