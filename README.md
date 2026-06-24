# 🚀 Smart API Gateway Platform

A production-style API Gateway built using FastAPI that routes requests to multiple microservices with authentication, rate limiting, and monitoring.

---

## 🧠 Overview  
This project simulates a real-world backend system where an API Gateway acts as a central entry point, handling security, logging, and routing for microservices.

---

## 🏗️ Architecture  
Client → API Gateway → Microservices (User Service, Data Service)

---

## 🚀 Features  
- API Gateway (FastAPI)  
- Microservices Architecture  
- API Key Authentication  
- Rate Limiting (per user)  
- Request Logging Middleware  
- Monitoring Dashboard (logs + usage)  
- Error handling for service failures  

---

## 🔐 Authentication  
All APIs require an API key in header:

x-api-key: abc123

Test keys:
- abc123  
- xyz789  

---

## ▶️ Run the Project  

Start services:
uvicorn services.user_service.main:app --port 8001  
uvicorn services.data_service.main:app --port 8002  

Start gateway:
uvicorn gateway.main:app --port 8000  

---

## 🧪 Test API  

Without API key → Unauthorized  

With API key:
curl -H "x-api-key: abc123" http://localhost:8000/user/users  

---

## 📊 Dashboard  
View API logs, latency, usage, and rate limits:

http://localhost:8000/dashboard  

---

## 🚦 Rate Limiting  
Max 5 requests per minute per user  
Prevents API abuse and improves system stability  

---

## 💡 Tech Stack  
- Python  
- FastAPI  
- REST APIs  
- Middleware  
