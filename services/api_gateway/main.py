from fastapi import FastAPI, Response
from services.modbus_collector.main import read_modbus
from services.processing_service.main import filter_data, aggregate_data

# Prometheus
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI()

# Metrics
REQUEST_COUNT = Counter("api_requests_total", "Total API Requests")

@app.get("/data")
def get_data():
    REQUEST_COUNT.inc()

    raw = read_modbus()
    filtered = filter_data(raw)
    aggregated = aggregate_data(filtered)

    return {
        "raw": raw,
        "filtered": filtered,
        "aggregated": aggregated
    }

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)