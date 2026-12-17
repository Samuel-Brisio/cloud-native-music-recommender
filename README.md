
# Cloud-Native Music Recommender

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat&logo=kubernetes&logoColor=white)
![ArgoCD](https://img.shields.io/badge/ArgoCD-EF7B4D?style=flat&logo=argo&logoColor=white)
![REST API](https://img.shields.io/badge/REST_API-005571?style=flat)
![MLOps](https://img.shields.io/badge/MLOps-6A5ACD?style=flat)
![CI/CD](https://img.shields.io/badge/CI%2FCD-2088FF?style=flat)

## Overview

A cloud-native music recommendation system designed to recommend playlists based on users' listening history through association rule mining.

The project combines machine learning, microservices, containerization, container orchestration, and continuous delivery to explore how intelligent applications can be deployed, maintained, and updated in cloud environments.

Developed as part of the Cloud Computing course at the Federal University of Minas Gerais (UFMG), the project focuses on integrating machine learning workflows with DevOps practices (MLOps).

## Project Objectives

- Develop a playlist recommendation system using association rules.
- Design a microservice-based application architecture.
- Expose recommendation functionality through a REST API.
- Containerize independent application components using Docker.
- Deploy and manage services using Kubernetes.
- Automate application deployments through ArgoCD.
- Support model updates independently of the recommendation service.
- Evaluate deployment latency and service availability during updates.

## System Architecture

The proposed architecture separates model generation from recommendation serving, allowing each component to evolve independently.

```mermaid
flowchart TD
    Dataset[Spotify Dataset]
    Git[Git Repository]
    Registry[Container Registry]
    Argo[ArgoCD]

    subgraph Kubernetes Cluster
        ML[Playlist Rules Generator]
        PVC[(Persistent Volume)]
        API[Recommendation REST API]
        Service[Kubernetes Service]

        ML -->|Save association rules| PVC
        PVC -->|Load latest model| API
        Service --> API
    end

    Dataset --> ML
    Git --> Argo
    Argo -->|Synchronize deployment| ML
    Argo -->|Synchronize deployment| API
    Registry -->|Container image| ML
    Registry -->|Container image| API

    Client[Client Application] -->|HTTP Request| Service
```

### 1. Playlist Rules Generator

Responsible for generating the recommendation model from historical playlist data.

Its responsibilities include:

- Processing Spotify playlist datasets.
- Identifying frequent combinations of songs.
- Generating association rules using Frequent Itemset Mining.
- Evaluating rules based on statistical metrics.
- Storing the generated model in shared persistent storage.

### 2. Recommendation Service

Responsible for providing playlist recommendations through a REST API.

Its responsibilities include:

- Receiving a collection of songs through HTTP requests.
- Loading the recommendation model.
- Applying association rules to generate recommendations.
- Returning recommendations in JSON format.
- Detecting model updates and loading the latest available version.

### 3. Client Application

Responsible for interacting with the recommendation service and supporting its evaluation.

Its responsibilities include:

- Sending HTTP requests to the recommendation API.
- Processing recommendation responses.
- Generating continuous requests during deployment updates.
- Supporting measurements of service availability and update latency.

### 4. Shared Persistent Storage

Kubernetes Persistent Volumes and Persistent Volume Claims provide shared storage between the model generation and recommendation components.

This architecture decouples model generation from recommendation serving, enabling model updates without requiring the recommendation service to be rebuilt.

## Machine Learning Approach

The recommendation system is based on **Frequent Itemset Mining (FIM)** and **Association Rule Mining**.

Rather than relying on user profiles or explicit ratings, the approach identifies relationships between songs based on their co-occurrence in existing playlists.

The recommendation workflow consists of:

1. Processing historical playlist data.
2. Identifying frequently occurring combinations of songs.
3. Generating association rules.
4. Receiving a collection of songs as input.
5. Applying relevant rules to generate playlist recommendations.

### Association Rules

Association rules represent relationships between sets of items.

For example:

```text
{Song A, Song B} -> {Song C}
```

This rule indicates that playlists containing Song A and Song B are also likely to contain Song C.

Two important metrics used in association rule mining are:

- **Support:** Measures how frequently a combination of items occurs in the dataset.
- **Confidence:** Measures how frequently the consequent occurs when the antecedent is present.

## Dataset

The project uses a sample of a Spotify playlist dataset provided as part of the Cloud Computing course.

| Dataset | Description |
|---|---|
| `2023_spotify_ds1.csv` | Approximately 240,000 playlists for initial model generation |
| `2023_spotify_ds2.csv` | Approximately 240,000 playlists for model update experiments |
| `2023_spotify_songs.csv` | Approximately 7,000 songs available for recommendations |

The two playlist datasets allow the simulation of changes in training data and the evaluation of model update workflows.

[Access the dataset](https://homepages.dcc.ufmg.br/~cunha/hosted/cloudcomp-2023s2-datasets/)

## REST API

### Generate Recommendations

```http
POST /api/recommender
Content-Type: application/json
```

Example request:

```json
{
    "songs": [
        "Yesterday",
        "Bohemian Rhapsody"
    ]
}
```

Example using cURL:

```bash
curl -X POST \
    http://<service-address>:<port>/api/recommender \
    -H "Content-Type: application/json" \
    -d '{"songs": ["Yesterday", "Bohemian Rhapsody"]}'
```

The service processes the provided songs using the available association rules to generate playlist recommendations.

## Cloud Infrastructure

### Docker

The architecture uses independent container images for:

- Model generation.
- Recommendation serving.

Containerization isolates application dependencies and provides reproducible execution environments.

### Kubernetes

Kubernetes is responsible for managing the application infrastructure, including:

- Container orchestration.
- Application deployments.
- Service discovery and network access.
- Pod replication.
- Persistent storage.
- Resource management.
- Application updates.

### ArgoCD

ArgoCD provides a GitOps-based approach to continuous delivery.

The deployment configuration is maintained in a Git repository, which acts as the source of truth for the desired application state.

ArgoCD monitors changes in the repository and synchronizes the Kubernetes environment with the updated configuration.

## CI/CD and MLOps

The project explores continuous delivery not only for application code but also for machine learning models and infrastructure configurations.

```mermaid
flowchart LR
    A[Code Changes] --> D[Git Repository]
    B[Infrastructure Changes] --> D
    C[Dataset Changes] --> D
    D --> E[ArgoCD]
    E --> F[Kubernetes]
    F --> G[Updated Application]
    F --> H[Updated Model]
```

### Application Updates

Changes to the application code are associated with new container image versions and deployment configurations.

### Infrastructure Updates

Changes to Kubernetes configuration files allow infrastructure properties, such as the number of application replicas, to be updated through the continuous delivery workflow.

### Model Updates

The model update workflow is designed to operate independently of application code updates.

```mermaid
sequenceDiagram
    participant Git as Git Repository
    participant Argo as ArgoCD
    participant ML as Model Generator
    participant Storage as Persistent Volume
    participant API as Recommendation API

    Git->>Argo: Dataset configuration update
    Argo->>ML: Trigger model generation
    ML->>ML: Generate association rules
    ML->>Storage: Save updated model
    API->>Storage: Detect model changes
    Storage-->>API: Load updated model
    Note over API: Serve recommendations using the latest model
```

This approach illustrates how machine learning workflows can be integrated into cloud-native applications without tightly coupling model generation and recommendation serving.

## Deployment Evaluation

The project considers three continuous delivery scenarios:

| Scenario | Objective |
|---|---|
| Application code update | Evaluate the deployment of a new container image |
| Infrastructure update | Evaluate changes in the number of application replicas |
| Dataset update | Evaluate model regeneration and synchronization |

The evaluation focuses on:

- Deployment latency.
- Model update latency.
- Service availability during updates.
- Application downtime.
- Consistency between the deployed configuration and the Git repository.

Continuous requests to the recommendation API can be used to observe application behavior throughout each update scenario.

## Technologies

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Frequent Itemset Mining, Association Rule Mining |
| Containerization | Docker |
| Container Orchestration | Kubernetes |
| Continuous Delivery | ArgoCD |
| Infrastructure Management | Kubernetes YAML Manifests |
| Persistent Storage | Kubernetes PV and PVC |
| Communication | REST API, HTTP, JSON |
| Version Control | Git, GitHub |
| Methodologies | DevOps, GitOps, MLOps |

## Engineering Concepts

This project explores several software engineering and cloud computing concepts:

- Microservice Architecture
- Separation of Concerns
- Distributed Systems
- Containerization
- Container Orchestration
- Declarative Infrastructure
- GitOps
- Continuous Integration and Continuous Delivery
- Persistent Storage
- Machine Learning Model Lifecycle
- Service Availability
- Infrastructure Scalability

## Getting Started

### Prerequisites

- Python
- Docker
- Kubernetes cluster
- kubectl
- ArgoCD
- Git
- Spotify playlist dataset

### Clone the Repository

```bash
git clone https://github.com/Samuel-Brisio/cloud-native-music-recommender.git

cd cloud-native-music-recommender
```

The application requires a Kubernetes environment configured with persistent storage, access to the container images, and the corresponding deployment manifests.

The original project was designed for the university's cloud computing infrastructure. Additional configuration may be required to reproduce the environment locally.

### Monitoring the Deployment

The following commands can be used to inspect the Kubernetes environment:

```bash
kubectl get pods
kubectl get deployments
kubectl get services
kubectl get pvc
```

Inspect application logs:

```bash
kubectl logs <pod-name>
```

Inspect deployment information:

```bash
kubectl describe deployment <deployment-name>
```

## Future Improvements

Potential extensions to the project include:

- Automated unit and integration testing.
- Automated container builds.
- Model versioning and rollback mechanisms.
- Infrastructure and application observability.
- Prometheus and Grafana integration.
- Horizontal Pod Autoscaling.
- Recommendation caching.
- API documentation using OpenAPI.
- Automated performance and load testing.
- Local development environment using Minikube or Kind.

## Academic Context

This project was developed as part of the undergraduate Computer Science program at the Federal University of Minas Gerais (UFMG).

Its primary purpose is to explore the integration of machine learning applications with modern cloud computing infrastructure and DevOps methodologies.

## Author

**Samuel Brísio**

Computer Science — Federal University of Minas Gerais (UFMG)

[![GitHub](https://img.shields.io/badge/GitHub-Samuel--Brisio-181717?style=flat&logo=github)](https://github.com/Samuel-Brisio)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Samuel_Brísio-0077B5?style=flat&logo=linkedin)](https://www.linkedin.com/in/samuel-brisio/)
