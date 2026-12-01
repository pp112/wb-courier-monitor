FROM python:3.12-slim AS base
WORKDIR /app
ENV PYTHONUNBUFFERED=1


FROM base AS mitmproxy
RUN pip install --no-cache-dir mitmproxy

COPY app/mitm_addon.py app/mitm_addon.py

CMD ["mitmdump", "-s", "app/mitm_addon.py", \
     "--allow-hosts", "^courier\\.wb\\.ru", \
     "--listen-port", "8080", \
     "--set", "confdir=/app/data/mitmproxy", \
     "--save-stream-file", "/app/data/wb_traffic_dump"]


FROM base AS monitor
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .
COPY app/ app/

CMD ["python", "main.py"]