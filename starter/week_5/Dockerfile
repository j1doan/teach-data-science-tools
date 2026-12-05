FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt stats.py ./
RUN pip install -r requirements.txt
CMD ["python", "stats.py", "data/ratings.csv"]
