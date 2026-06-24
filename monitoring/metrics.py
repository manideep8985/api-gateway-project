logs = []

def log_request(path, status_code, latency):
    logs.append({
        "path": path,
        "status": status_code,
        "latency": latency
    })