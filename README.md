# Smart API Gateway

## Features
- API Gateway (FastAPI)
- Microservices Architecture
- API Key Authentication
- Rate Limiting
- Dashboard Monitoring

## Run

Start services:
uvicorn services.user_service.main:app --port 8001
uvicorn services.data_service.main:app --port 8002

Start gateway:
uvicorn gateway.main:app --port 8000