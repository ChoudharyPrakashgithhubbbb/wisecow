# Accuknox DevOps Trainee Practical Assessment

## Project Overview

This repository contains my implementation of the Accuknox DevOps Trainee Practical Assessment.

The project covers containerization, Kubernetes deployment, TLS security, CI/CD automation, and Linux/Python scripting.

## Problem Statement 1: Wisecow Containerization and Kubernetes Deployment

### Application

Wisecow is a web application that generates random cow messages using Fortune and Cowsay.

### Technologies Used

- Docker
- Kubernetes
- Minikube
- NGINX Ingress Controller
- GitHub Actions
- Docker Hub
- TLS/SSL
- GitHub Actions Self-hosted Runner

### Implementation

1. Created a Dockerfile using Ubuntu 24.04.
2. Installed application dependencies and containerized Wisecow.
3. Built and pushed Docker images to Docker Hub.
4. Created Kubernetes Deployment with two replicas.
5. Created Kubernetes Service to expose the application.
6. Configured NGINX Ingress Controller.
7. Configured TLS using a Kubernetes TLS Secret.
8. Configured GitHub Actions for automated image building and deployment.
9. Configured a self-hosted GitHub Actions runner on Windows.

### CI/CD Workflow

On every push to the `main` branch:

1. GitHub Actions triggers the workflow.
2. Docker image is built.
3. Image is tagged using the Git commit SHA.
4. Image is pushed to Docker Hub.
5. Kubernetes manifests are applied.
6. Deployment image is updated.
7. Kubernetes rollout status is verified.

### TLS Verification

The application was tested using HTTPS through the NGINX Ingress Controller.

Verified successful HTTP 200 response over HTTPS.

---

## Problem Statement 2: Scripting

Implemented two automation scripts using Bash and Python.

### 1. System Health Monitoring Script

**File:** `scripts/system_health_monitor.sh`

**Language:** Bash

Features:
- Monitors CPU utilization.
- Monitors memory utilization.
- Checks disk utilization.
- Counts running processes.
- Logs alerts when configured thresholds are exceeded.

Default alert thresholds:
- CPU: 80%
- Memory: 80%
- Disk: 80%

Tested using Ubuntu 24.04 Docker container.

### 2. Application Health Checker

**File:** `scripts/application_health_checker.py`

**Language:** Python

Features:
- Checks application availability through HTTP/HTTPS.
- Checks HTTP status codes.
- Measures response time.
- Handles connection errors and timeouts.
- Verifies SSL certificates.
- Records results in a log file.
- Returns appropriate exit codes for success and failure.

**Successful test:**
- URL: `https://example.com`
- HTTP Status: 200
- Result: UP

**Failure test:**
- URL: `http://127.0.0.1:9999`
- Result: DOWN

### Running the Scripts

System health monitoring:

```bash
bash scripts/system_health_monitor.sh
```

Application health checking:

```bash
python scripts/application_health_checker.py https://example.com
```

---

## Repository Structure

```text
wisecow/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── scripts/
│   ├── system_health_monitor.sh
│   └── application_health_checker.py
├── tls/                  # Local TLS files; not committed
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
└── wisecow.sh
```

## Security

- TLS private key and certificate files are excluded from Git.
- Docker Hub credentials are stored as GitHub Actions secrets.
- Kubernetes TLS Secret is used for HTTPS communication.
- SSL certificate verification is enabled in the Python health checker.
- Generated log files are excluded from Git.

## Project Status

Both assessment problem statements have been implemented and tested.

- [x] Docker image creation
- [x] Kubernetes Deployment
- [x] Kubernetes Service
- [x] TLS configuration
- [x] GitHub Actions CI/CD
- [x] Docker Hub image publishing
- [x] System Health Monitoring Script
- [x] Application Health Checker
- [x] Script testing and GitHub upload

## Author

Prakash Chaudhary

GitHub Repository: https://github.com/ChoudharyPrakashgithhubbbb/wisecow
