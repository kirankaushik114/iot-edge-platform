FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install opcua pymodbus fastapi

ENV PYTHONPATH=/app

CMD ["python", "-m", "services.opcua_bridge.main"]