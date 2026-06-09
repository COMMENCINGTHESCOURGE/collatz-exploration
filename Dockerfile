FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "collatz_sieve.py", "--start", "1", "--end", "1000000", "--threads", "8"]
