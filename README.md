# SkillMe Week 1: Git Basics & First Dockerfile

This is a tiny Flask web app packaged into a Docker container for Week 1 of the SkillMe DevOps internship.

## Prerequisites
- Docker installed and running

## How to Build the Image
Run this command in the project folder:
`docker build -t devdeploy .`

## How to Run the Container
Run this command to start the app:
`docker run -d -p 8000:8000 --name my-first-container devdeploy`

## How to View the App
Open your browser and go to:
- http://localhost:8000
- http://localhost:8000/notes
- http://localhost:8000/health