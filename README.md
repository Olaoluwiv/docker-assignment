# BetzyTech Love Calculator

## Application Overview

BetzyTech Love Calculator is a simple web application that generates a random compatibility percentage for two names.

**Technology Stack**
- Frontend: HTML, CSS, JavaScript, Nginx
- Backend: Python, FastAPI
- Database: SQLite
- Containerization: Docker and Docker Compose

## Project Structure

```text
## Project Structure

```text
betzytech-love-calculator/
│
├── backend/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── frontend/
│   ├── Dockerfile
│   ├── app.js
│   ├── index.html
│   ├── nginx.conf
│   └── style.css
│
├── screenshots/
│   ├── docker-images.png
│   ├── dockerhub-repository.png
│   ├── docker-volumes.png
│   ├── docker-network.png
│   ├── docker-compose.png
│   └── love-calculator-homepage.png
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

```

## Docker Hub

Docker images are published on Docker Hub.

**Docker Hub Profile:**  
https://hub.docker.com/u/olaoluwiv

**Frontend Repository:**  
https://hub.docker.com/r/olaoluwiv/betzytech-love-calculator-frontend

**Backend Repository:**  
https://hub.docker.com/r/olaoluwiv/betzytech-love-calculator-backend

## Build and Run

Build the images and start the application:

```bash
docker compose up -d --build
```

Access the application:

- Frontend: http://localhost:8086
- Backend: http://localhost:8007
- API Documentation: http://localhost:8007/docs

## Docker Volume

The application uses a named Docker volume called `love-calculator-data` to persist SQLite database records.

The backend uses this environment variable:

```yaml
DATABASE_PATH: /data/love_calculator.db
```

The volume is mounted at `/data` inside the backend container.

Create the volume if it does not already exist:

```bash
docker volume create love-calculator-data
```

The database remains available when containers are restarted or recreated, as long as the volume is not deleted.

## Container Communication

Docker Compose creates a default network for the application.

- The frontend container runs Nginx.
- The backend container runs FastAPI.
- Nginx forwards API requests to `http://backend:8000`.
- Docker Compose uses the backend service name `backend` to locate the backend container.

Request flow:

```text
Browser
   |
   v
Frontend (Nginx)
   |
   v
Backend (FastAPI)
   |
   v
SQLite Database
```

## Docker Compose Commands

Start the application:

```bash
docker compose up -d
```

Rebuild and start:

```bash
docker compose up -d --build
```

View running containers:

```bash
docker compose ps
```

Restart services:

```bash
docker compose restart
```

Stop and remove containers and the default network:

```bash
docker compose down
```

**Note:** `docker compose down` does not delete the named database volume. Avoid using `docker compose down -v` if you want to preserve the database.

## Project Purpose

This project demonstrates practical experience with:

- Docker image creation
- Docker Compose
- Container networking
- Persistent storage with Docker volumes
- Nginx reverse proxy
- FastAPI backend development
- SQLite database integration
- Docker Hub image publishing
- 
- ## Application Screenshot
<img width="1281" height="643" alt="image" src="https://github.com/user-attachments/assets/0581a3d8-8e3a-476a-880d-066f481b552f" />

