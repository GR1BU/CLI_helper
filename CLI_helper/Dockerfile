FROM python:3.11-slim

WORKDIR /app

COPY . /app

RUN pip install --upgrade pip

# Якщо pipenv:
# RUN pip install pipenv
# RUN pipenv install --system --deploy

# Якщо poetry:
RUN pip install poetry
RUN poetry config virtualenvs.create false
RUN poetry install --no-dev

CMD ["python", "main.py"]
