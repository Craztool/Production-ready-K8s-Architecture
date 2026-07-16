# ☁️ Cloud-Native E-Commerce Backend (Kubernetes)

This repository contains a Production-ready Kubernetes architecture for an E-commerce backend application. It demonstrates the deployment of a stateless Python (Flask) API connected to a stateful PostgreSQL database, utilizing modern DevOps best practices.

## 🏗️ Architecture Overview

```mermaid
graph TD
    Client((Client / Browser)) -->|HTTP Request| Ingress[Ingress Controller<br>api.my-ecommerce.com]
    
    subgraph Kubernetes Cluster
        Ingress -->|Routes to| BackendSVC[Backend Service<br>ClusterIP]
        
        subgraph Stateless Tier
            BackendSVC --> BackendPod1(Backend Pod 1<br>Flask API)
            BackendSVC --> BackendPod2(Backend Pod 2<br>Flask API)
        end
        
        BackendPod1 -.->|DB Connection| HeadlessSVC[Postgres Headless Service<br>ClusterIP: None]
        BackendPod2 -.->|DB Connection| HeadlessSVC
        
        subgraph Stateful Tier
            HeadlessSVC --> DB(PostgreSQL StatefulSet<br>postgres-0)
            DB --- PV[(Persistent Volume<br>1Gi RWO)]
        end
        
        Secret((K8s Secret<br>DB Credentials)) -.->|Injected as ENV| BackendPod1
        Secret -.->|Injected as ENV| BackendPod2
        Secret -.->|Injected as ENV| DB
    end
```

## 🛠️ Tech Stack & Key Concepts
* **Kubernetes (K8s):** Deployments, StatefulSets, Services (ClusterIP & Headless), Ingress, Secrets.
* **Backend:** Python 3.9, Flask (Containerized with Alpine Linux for minimal image size).
* **Database:** PostgreSQL 13.
* **Infrastructure Patterns Implemented:**
  * **Stateful Workloads:** Using `StatefulSet` and `volumeClaimTemplates` to ensure database data persistence across pod restarts.
  * **Service Discovery:** Utilizing a Headless Service (`clusterIP: None`) for direct DNS resolution to the database pod, avoiding random load balancing.
  * **High Availability:** Running multiple replicas of the backend API.
  * **Self-Healing:** Configured `livenessProbe` and `readinessProbe` to automatically manage traffic and restart deadlocked containers.
  * **Resource Management:** Explicit CPU and Memory `requests` and `limits` to prevent node starvation (OOM issues).
  * **Secret Management:** Decoupled database credentials using Kubernetes Secrets injected as environment variables.

## 📁 Repository Structure
```text
.
├── backend.py/
│   ├── app.py              # Flask Application source code
│   ├── requirements.txt    # Python dependencies
│   └── Dockerfile          # Optimized Alpine Dockerfile
├── k8s/
│   ├── postgres-secret.yaml      # Encrypted DB credentials (Base64)
│   ├── postgres-statefulset.yaml # DB deployment & Persistent Volume
│   ├── postgres-service.yaml     # Headless Service for DB
│   ├── backend-deployment.yaml   # API Deployment (2 replicas + Probes)
│   ├── backend-service.yaml      # Internal Load Balancer for API
│   └── backend-ingress.yaml      # Nginx Ingress routing rules
```

## 🚀 How to Deploy Locally

1. **Start a local Kubernetes cluster** (e.g., Minikube, kind, or Docker Desktop).
2. **Enable Ingress Controller** (if using Minikube):
   ```bash
   minikube addons enable ingress
   ```
3. **Apply all Kubernetes manifests:**
   ```bash
   kubectl apply -f k8s/
   ```
4. **Verify the pods are running:**
   ```bash
   kubectl get pods
   ```
5. **Local DNS mapping:** Add the following line to your `/etc/hosts` (Linux/Mac) or `C:\Windows\System32\drivers\etc\hosts` (Windows) file:
   ```text
   127.0.0.1 api.my-ecommerce.com
   ```
6. **Test the API:**
   Open your browser and navigate to `http://api.my-ecommerce.com/`.
