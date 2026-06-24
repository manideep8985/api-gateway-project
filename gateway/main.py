from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
import requests
import time

# ✅ 1. Create app
app = FastAPI()

# ✅ 2. Global variables
metrics_log = []

API_KEYS = {
    "abc123": "User A",
    "xyz789": "User B"
}

usage_tracker = {}

SERVICES = {
    "user": "http://localhost:8001",
    "data": "http://localhost:8002"
}

# ✅ 3. FIRST middleware → logging
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    latency = time.time() - start

    metrics_log.append({
        "path": str(request.url.path),
        "status": int(response.status_code),
        "latency": round(latency, 4)
    })

    return response


# ✅ ✅ 4. SECOND middleware → API key auth (ADD HERE)
@app.middleware("http")
async def api_key_auth(request: Request, call_next):
    import time

    # ✅ Skip for dashboard & home
    if request.url.path in ["/", "/dashboard"]:
        return await call_next(request)

    api_key = request.headers.get("x-api-key")

    if not api_key or api_key not in API_KEYS:
        return HTMLResponse(
            content="<h3>Unauthorized: Invalid API Key</h3>",
            status_code=401
        )

    # ✅ Identify user
    user = API_KEYS[api_key]

    # ✅ INIT user rate tracking
    now = time.time()
    user_requests = rate_limit.setdefault(user, [])

    # ✅ Remove old requests outside window
    user_requests = [t for t in user_requests if now - t < WINDOW]
    rate_limit[user] = user_requests

    # ✅ CHECK LIMIT
    if len(user_requests) >= RATE_LIMIT:
        return HTMLResponse(
            content="<h3>Rate limit exceeded. Try again later.</h3>",
            status_code=429
        )

    # ✅ ADD new request
    user_requests.append(now)

    # ✅ Track usage
    usage_tracker[user] = usage_tracker.get(user, 0) + 1

    return await call_next(request)

# ✅ 5. Routes

@app.get("/{service}/{path:path}")
async def gateway(service: str, path: str):

    if service not in SERVICES:
        return {"error": "Service not found"}

    url = f"{SERVICES[service]}/{path}"

    try:
        response = requests.get(url)
        return response.json()
    except:
        return {"error": f"{service} service not running"}

usage_tracker = {}
rate_limit = {}
@app.get("/dashboard")
def dashboard():

    html = "<h2>API Dashboard</h2><table border='1'>"
    html += "<tr><th>Path</th><th>Status</th><th>Latency</th></tr>"

    # ✅ Safe loop for metrics
    for item in metrics_log:
        try:
            path = item.get("path", "NA")
            status = item.get("status", "NA")
            latency = item.get("latency", "NA")

            html += f"<tr><td>{path}</td><td>{status}</td><td>{latency}</td></tr>"
        except:
            pass

    html += "</table>"

    # ✅ SAFE usage section
    html += "<h3>Usage</h3><ul>"
    for user, count in usage_tracker.items():
        html += f"<li>{user}: {count} requests</li>"
    html += "</ul>"

    # ✅ SAFE rate limit section
    html += "<h3>Rate Limit</h3><ul>"
    for user, requests in rate_limit.items():
        html += f"<li>{user}: {len(requests)} requests (last 60s)</li>"
    html += "</ul>"

    return HTMLResponse(content=html)

@app.get("/")
def home():
    return {"message": "Gateway running"}