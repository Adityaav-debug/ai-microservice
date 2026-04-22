# AI Microservice (Dockerized)

## 🚀 Overview
This is a simple AI microservice for sentiment analysis using FastAPI.

---

## 📦 Build Docker Image
```bash
docker build -t ai-microservice .
```

## ▶️ Run Container
```bash
docker run -p 8000:8000 ai-microservice
```

## 🧪 Test Endpoints

### Health Check
```bash
curl http://localhost:8000/health
```

### Predict
```bash
curl -X POST http://localhost:8000/predict \
-H "Content-Type: application/json" \
-d '{"text":"I am happy"}'
```

## ⚙️ Environment Variables
- `PORT`: Port to run the application (default: 8000)
- `MODEL_NAME`: Name of the model used (default: mock-sentiment)
