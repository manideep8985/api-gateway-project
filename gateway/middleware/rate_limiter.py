from fastapi import Request, HTTPException
import time

requests_log = {}

LIMIT = 5   # requests
WINDOW = 60 # seconds

async def rate_limiter(request: Request):
    ip = request.client.host
    now = time.time()

    requests_log.setdefault(ip, [])
    requests_log[ip] = [t for t in requests_log[ip] if now - t < WINDOW]

    if len(requests_log[ip]) >= LIMIT:
        raise HTTPException(status_code=429, detail="Too many requests")

    requests_log[ip].append(now)