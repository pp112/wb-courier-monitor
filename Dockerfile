FROM python:3.12-slim AS base
WORKDIR /app
ENV PYTHONUNBUFFERED=1


FROM base AS mitmproxy
RUN pip install --no-cache-dir mitmproxy

COPY app/mitm_addon.py app/proxy_supervisor.py app/

CMD ["python", "app/proxy_supervisor.py"]


FROM base AS monitor
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .
COPY app/ app/

CMD ["python", "main.py"]