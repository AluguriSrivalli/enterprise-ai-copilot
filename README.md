# Enterprise AI Support Copilot

An AI-powered enterprise customer support platform built to demonstrate backend engineering, API development, containerization, cloud deployment, and applied AI engineering skills.

This project is being developed as a hands-on learning project while transitioning from DevOps Engineering to Forward Deployed Engineering (FDE).

---

## Project Objectives

Build an enterprise-ready support ticket management system that will progressively incorporate:

- Python backend development
- REST API development using FastAPI
- Ticket classification and priority detection
- Data persistence
- Automated testing
- API authentication and validation
- Docker containerization
- AWS cloud deployment
- LLM integration
- Retrieval-Augmented Generation (RAG)
- AI agent workflows
- Monitoring and observability

---

## Current Features

### 1. Ticket Classification

Automatically categorizes customer support tickets into:

- Billing
- Account Access
- Technical Issue
- Product Inquiry
- General Inquiry

### 2. Priority Detection

Automatically assigns ticket priorities:

- High
- Medium
- Low

### 3. Ticket Management

Supports:

- Creating tickets
- Retrieving all tickets
- Retrieving a ticket by ID
- Updating ticket status
- Saving and loading tickets using JSON storage

### 4. REST API

Built using FastAPI.

Available endpoints:

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| GET | `/health` | Application health check | Public |
| POST | `/tickets` | Create a ticket | Required |
| GET | `/tickets` | Retrieve tickets | Required |
| GET | `/tickets/{ticket_id}` | Retrieve a specific ticket | Required |
| PATCH | `/tickets/{ticket_id}` | Update ticket status | Required |

### 5. Pagination and Filtering

The ticket listing endpoint supports:

- Pagination using `skip` and `limit`
- Filtering by ticket status
- Filtering by ticket priority
- Maximum page size of 100

Examples:

```text
GET /tickets?skip=0&limit=10

GET /tickets?skip=10&limit=10

GET /tickets?status_filter=Open

GET /tickets?priority_filter=High

GET /tickets?status_filter=Open&priority_filter=High
```

### 6. API Authentication

Protected endpoints use API-key authentication through the `X-API-Key` HTTP header.

The API key is supplied through the `COPILOT_API_KEY` environment variable.

The health endpoint remains publicly accessible for health monitoring.

### 7. Logging and Validation

- Application logging using Python logging
- Request validation using Pydantic
- HTTP error handling
- Input validation
- Parameter validation

### 8. Automated Testing

Testing framework:

- pytest
- FastAPI TestClient
- HTTPX
- Temporary test data using pytest fixtures

### 9. Docker Containerization

The application can be packaged and executed using Docker.

Docker configuration includes:

- Python 3.13 slim base image
- Dependency installation
- Application source packaging
- Environment variable configuration
- Port mapping
- Container execution
- Persistent Docker volumes

---

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.13 |
| Backend Framework | FastAPI |
| Data Validation | Pydantic |
| API Server | Uvicorn |
| Testing | pytest |
| HTTP Testing | HTTPX |
| Version Control | Git |
| Repository Hosting | GitHub |
| Containerization | Docker |
| Cloud Platform (planned) | AWS |
| Database (planned) | PostgreSQL |
| AI Integration (planned) | OpenAI / Anthropic |

---

## Project Structure

```text
enterprise-ai-copilot/
│
├── app/
│   ├── __init__.py
│   ├── classifier.py
│   ├── ticket_service.py
│   └── storage.py
│
├── data/
│   └── tickets.json
│
├── tests/
│   ├── test_classifier.py
│   └── test_api.py
│
├── .gitignore
├── .dockerignore
├── Dockerfile
├── requirements.txt
├── api.py
├── main.py
├── ticket_classifier.py
└── README.md
```

Note: Local ticket data and virtual environments are excluded from Git where configured.

---

## Local Development Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/enterprise-ai-copilot.git

cd enterprise-ai-copilot
```

### 2. Create a Python virtual environment

```bash
py -3.13 -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

---

## Running the Application Locally

### 1. Configure the API key

Windows PowerShell:

```powershell
$env:COPILOT_API_KEY = "dev-local-key-12345"
```

Use a secure secret in real deployments.

### 2. Start the FastAPI server

```bash
python -m uvicorn api:app --reload
```

### 3. Access the application

Health check:

http://127.0.0.1:8000/health

Interactive API documentation:

http://127.0.0.1:8000/docs

OpenAPI schema:

http://127.0.0.1:8000/openapi.json

---

## API Authentication

Protected API requests require the following HTTP header:

```text
X-API-Key: dev-local-key-12345
```

Example using PowerShell:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/tickets" `
  -Headers @{"X-API-Key" = "dev-local-key-12345"}
```

The `/health` endpoint does not require authentication.

---

## Running Automated Tests

Run all tests:

```bash
python -m pytest -v
```

Run classifier tests:

```bash
python -m pytest tests/test_classifier.py -v
```

Run API tests:

```bash
python -m pytest tests/test_api.py -v
```

---

## Running with Docker

### 1. Verify Docker

```bash
docker version

docker run hello-world
```

### 2. Build the Docker image

```bash
docker build -t enterprise-ai-copilot:v1 .
```

### 3. Run the Docker container

```powershell
docker run -d `
  --name enterprise-ai-copilot `
  -p 8000:8000 `
  -e COPILOT_API_KEY=dev-local-key-12345 `
  enterprise-ai-copilot:v1
```

### 4. Access the containerized application

Health check:

http://127.0.0.1:8000/health

API documentation:

http://127.0.0.1:8000/docs

### 5. View container logs

```bash
docker logs enterprise-ai-copilot
```

Follow logs:

```bash
docker logs -f enterprise-ai-copilot
```

### 6. Stop the container

```bash
docker stop enterprise-ai-copilot
```

### 7. Remove the container

```bash
docker rm enterprise-ai-copilot
```

---

## Docker Persistent Storage

Create a Docker volume:

```bash
docker volume create copilot-data
```

Run the application with persistent storage:

```powershell
docker run -d `
  --name enterprise-ai-copilot `
  -p 8000:8000 `
  -e COPILOT_API_KEY=dev-local-key-12345 `
  -v copilot-data:/app/data `
  enterprise-ai-copilot:v1
```

This keeps application data separate from the container lifecycle.

---

## Development Roadmap

| Phase | Focus | Status |
|---|---|---|
| Days 1–3 | Python fundamentals, modules, JSON, testing | Completed lessons |
| Days 4–6 | FastAPI, REST APIs, validation, authentication, pagination | Completed lessons |
| Day 7 | Docker containerization | In progress |
| Days 8–18 | Backend engineering and database development | Planned |
| Days 19–36 | Frontend development and AWS deployment | Planned |
| Days 37–54 | LLMs, RAG, AI agents and evaluations | Planned |
| Days 55–72 | Kubernetes, Terraform and observability | Planned |
| Days 73–90 | Customer discovery, deployment and capstone | Planned |

---

## Planned Architecture

The future version of this project will progressively evolve into:

```text
                 Customer
                    |
                    v
              Next.js Frontend
                    |
                    v
               FastAPI Backend
                    |
          +---------+---------+
          |         |         |
          v         v         v
       Ticket      LLM       Auth
       Service   Service    Service
          |         |
          v         v
      PostgreSQL   RAG
                    |
                    v
                AI Agents
                    |
                    v
              External Tools
```

Planned infrastructure:

- AWS ECS / EKS
- Amazon ECR
- Amazon RDS PostgreSQL
- Terraform
- Kubernetes
- Prometheus and Grafana
- OpenTelemetry

---

## Engineering Practices

This project follows these development practices:

- Modular Python code
- Separation of business logic and API routes
- Input validation
- Automated testing
- Version control using Git
- Environment-based configuration
- Docker-based development
- Secure handling of credentials
- Logging and error handling
- Incremental implementation and documentation

---

## Current Limitations

This is an educational project under active development.

Current limitations include:

- JSON-based storage is not suitable for concurrent production workloads.
- API-key authentication is a basic learning implementation.
- No user-level authorization or tenant isolation yet.
- No production database integration yet.
- No production cloud deployment yet.
- No AI-powered ticket resolution yet.

These capabilities will be introduced in future development phases.

---

## Project Goal

The ultimate goal is to transform this project into an enterprise-grade AI Support Copilot that demonstrates practical skills in:

- Backend and API engineering
- Cloud infrastructure
- Containerization and orchestration
- Generative AI integration
- RAG and agentic workflows
- Production observability
- Customer-facing engineering
- Enterprise solution delivery

Built as a hands-on Forward Deployed Engineer learning project.
