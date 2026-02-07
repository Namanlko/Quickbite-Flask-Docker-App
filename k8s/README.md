# ☸️ Kubernetes Deployment on KIND Cluster

This project is successfully deployed on a **KIND (Kubernetes IN Docker) cluster**, demonstrating real-world container orchestration skills including namespace isolation, deployments, scaling, and service exposure.

### 📌 Prerequisites

Make sure the following tools are installed:

* Docker
* kubectl
* KIND
* Git


### 🔹 Step 1) Clone Repository

```bash
git clone https://github.com/Namanlko/Quickbite-Flask-Docker-App.git
cd Quickbite-Flask-Docker-App
```

### 🔹 Step 2) Build Docker Image

```bash
docker build -t quickbite-app:latest .
```

### 🔹 Step 3) Tag & Push Image to DockerHub

```bash
docker tag quickbite-app namanlko/quickbite-app:latest
docker login
docker push namanlko/quickbite-app:latest
```

👉 Image Repository:
[https://hub.docker.com/r/namanlko/quickbite-app](https://hub.docker.com/r/namanlko/quickbite-app)


### 🔹 Step 4) Create Kubernetes Namespace

```bash
kubectl apply -f namespace.yml
kubectl config set-context --current --namespace=quickbite-app-ns
```

**Verify:**

```bash
kubectl get ns
```

### 🔹 Step 5) Deploy Application

```bash
kubectl apply -f deployment.yml
```

**Check pods:**

```bash
kubectl get pods
```

### 🔹 Step 6) Scaling the Deployment

**Scale up:**

```bash
kubectl scale deployment quickbite-app-deployment --replicas=10
```

**Scale down:**

```bash
kubectl scale deployment quickbite-app-deployment --replicas=5
```

### 🔹 Step 7) Expose Application via Service

```bash
kubectl apply -f service.yml
kubectl get services
```

### 🔹 Step 8) Allow Traffic (Ubuntu Firewall)

```bash
sudo ufw enable
sudo ufw allow 80/tcp
sudo ufw reload
```

### 🔹 Step 9) Access Application Using Port Forwarding

```bash
kubectl port-forward service/quickbite-app-service 80:80 --address=0.0.0.0
```

**Now open:**

```
http://<YOUR_SERVER_PUBLIC_IP>
```

**Health Check:**

```
http://<YOUR_SERVER_PUBLIC_IP>/health
```


## 🏗️ Kubernetes Architecture

```
DockerHub → KIND Cluster → Deployment → Replica Pods → Service → User
```