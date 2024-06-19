FROM python:3.12

WORKDIR /app

COPY requirements.txt .

COPY ./ ./

COPY ./Service ./Service

RUN pip install -r requirements.txt

CMD [ "python", "./main.py" ]