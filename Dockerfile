FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

RUN apt-get update &&     apt-get install -y wget libnss3 libatk1.0-0 libatk-bridge2.0-0 libcups2     libxkbcommon0 libxcomposite1 libxrandr2 libxdamage1 libpango-1.0-0     libcairo2 libasound2 libdrm2 libgbm1 &&     rm -rf /var/lib/apt/lists/*

RUN playwright install chromium

COPY . .

CMD ["pytest", "-v", "--alluredir=allure-results"]
