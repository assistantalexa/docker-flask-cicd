# Dockerized Flask Application with CI/CD

## Project Overview
This project demonstrates a simple Flask web application containerized using Docker. It uses Gunicorn as the production application server and includes automated tests with pytest.

## Technologies Used
- Python
- Flask
- Docker
- Gunicorn
- Pytest
- Git

## Features
- Flask web application
- Health check endpoint
- Docker containerization
- Gunicorn production server
- Automated application tests

## Application Endpoints
- `/` — Home page
- `/health` — Application health status

## Run Locally

```bash
pip install -r requirements.txt
python app.py
```

## Run with Docker

Build the Docker image:

```bash
docker build -t flask-devops-app .
```

Run the container:

```bash
docker run -d --name flask-app -p 5000:5000 flask-devops-app
```

Open `http://localhost:5000` in your browser.

## Run Tests

```bash
pytest
```

## Project Status
Dockerization and automated tests are completed. GitHub Actions CI/CD will be configured next.
