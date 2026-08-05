from prometheus_client import Counter, Gauge, Histogram, Summary

REQUEST_COUNTER = Counter(
    "demo_requests_total",
    "Total number of requests"
)

ACTIVE_USERS = Gauge(
    "demo_active_users",
    "Current active users"
)

REQUEST_DURATION = Histogram(
    "demo_request_duration_seconds",
    "Duration of requests"
)

PAYLOAD_SIZE = Summary(
    "demo_payload_size_bytes",
    "Payload size"
)