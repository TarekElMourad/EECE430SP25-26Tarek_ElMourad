# Assignment 5 – Dockerized Volleyball Player Management System

## Overview
This is the Dockerized version of the "Player List" volleyball project from Assignment 4.

## GitHub Repository
https://github.com/TarekElMourad/EECE430SP25-26Tarek_ElMourad.git

## How to Build and Run with Docker

### Prerequisites
- Docker Desktop installed and running

### 1. Build the Docker Image
```bash
docker build -t volleyball-app .
```

### 2. Run the Docker Container
```bash
docker run -p 8000:8000 -d volleyball-app
```

### 3. Access the Application
Open your browser and go to:
- Home page: http://localhost:8000
- Add Player: http://localhost:8000/add_player/
- View Players: http://localhost:8000/view_players/

### 4. Stop the Container
```bash
docker ps                    # find the container ID
docker stop <container_id>   # stop the container
```

## Running from GitHub
### Pull and run the image from GitHub Container Registry:
```bash
docker pull ghcr.io/tarekelmourad/volleyball-app:latest
docker run -p 8000:8000 -d ghcr.io/tarekelmourad/volleyball-app:latest
```

## Project Structure
```
assignment5/
├── Dockerfile
├── requirements.txt
├── .dockerignore
├── manage.py
├── README.md
├── volleyball_project/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── players/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── apps.py
└── templates/
    ├── index.html
    ├── add_player.html
    ├── view_players.html
    ├── edit_player.html
    └── delete_player.html
```
