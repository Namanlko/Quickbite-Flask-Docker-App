# 🍔 QuickBite – Dockerized Flask Food Delivery UI

A modern, responsive **Food Delivery Web Application UI** built with **Flask** and **HTML/CSS**, fully **containerized using Docker**.
This project demonstrates how a Python Flask backend can serve a production-style frontend and health endpoint inside a Docker container.

> Ideal for **DevOps demos**, **Docker learning**, **CI/CD pipelines**, and **cloud deployments**.


## 🚀 Features

* 🍕 Modern food delivery **landing page UI**.
* 🎨 Dark theme with professional CSS styling.
* ⚡ Built using **Flask (Python)**.
* 🐳 Fully **Dockerized** application.
* ❤️ Dedicated **/health** endpoint means Kubernetes ready.
* 📦 Lightweight Python 3.12 slim image.
* 🔌 Runs on port **80** inside the container.

## 🧱 Project Structure
```
├── Dockerfile
├── app.py
├── run.py
├── requirements.txt
└── README.md
```

## 🛠️ Tech Stack

| Technology   | Usage            |
| ------------ | ---------------- |
| Python 3.12  | Backend runtime  |
| Flask        | Web framework    |
| HTML / CSS   | Frontend UI      |
| Docker       | Containerization |
| Font Awesome | Icons            |


## 🐳 Docker Usage

### 1) Build Docker Image

```bash
docker build -t quickbite-flask-app .
```

### 2) Run Docker Container

```bash
docker run -p 80:80 quickbite-flask-app
```

### 3) Access Application

```
http://localhost
```

**Health Check:**

```
http://localhost/health
```

## 👨‍💻 Author

**Naman Pandey**
DevOps & Cloud Enthusiast
Docker • AWS • Terraform • Kubernetes • CI/CD
