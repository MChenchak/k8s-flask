FROM python:3-alpine

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt && python -m ensurepip --upgrade && python -m pip install --upgrade pip setuptools


COPY . .

EXPOSE 5000 

CMD ["python", "app.py"]