# 🚀 Cloud-Native Local LLM Deployment (K8s)

A complete, end-to-end local deployment of a Small Language Model (SLM) using a cloud-native microservices architecture. Designed to run efficiently on resource-constrained environments (e.g., an 8GB Unified Memory Mac).

## 🏗️ Architecture Overview

This project simulates an industrial-grade AI inference cluster on a single physical machine:

1. **Inference Engine:** DistilGPT2 (82M parameters), chosen for ultra-low memory footprint. Weights are baked directly into the Docker image to eliminate network bottlenecks and achieve millisecond cold-starts.  

2. **Backend API:** FastAPI + Uvicorn serving as the RESTful interface.  

3. **Orchestration:** Kubernetes (Minikube) managing `Deployment` replicas for parallel processing and a `NodePort Service` for internal round-robin load balancing.  

4. **Frontend & Gateway:** A Streamlit interactive UI exposed to the public internet via an SSH reverse tunnel.  

## ⚙️ Tech Stack

- **Containerization:** Docker  
- **Orchestration:** Kubernetes (Minikube), kubectl  
- **AI/ML:** PyTorch, Hugging Face Transformers  
- **Web:** FastAPI, Streamlit  

## 🚀 How to Run Locally

### 1. Download Model Weights

Before building the image, download the DistilGPT2 weights to your local machine:

```python
from transformers import pipeline
pipeline('text-generation', model='distilgpt2').save_pretrained('./local_model')
````

### 2. Build the Docker Image

```bash
docker build -t real-slm-api:v2 .
minikube image load real-slm-api:v2
```

### 3. Deploy to Kubernetes

```bash
kubectl apply -f k8s-real-setup.yaml
```

### 4. Expose Service and Run Frontend

Get the internal K8s NodePort URL:

```bash
minikube service slm-model-service --url
```

Update the `API_URL` in `streamlit_app.py` with the port obtained above, then run the UI:

```bash
pip install streamlit requests
streamlit run streamlit_app.py
```
