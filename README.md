# Back-End-Development-Pictures

A Flask REST API microservice for managing concert picture metadata.

## Environment Setup

This project was created using the course-provided microservice project template.

### Requirements
- Python 3
- Flask 3.x
- Pytest 8.x

### Setup Instructions

Run the provided setup script:

```bash
bash bin/setup.sh
```

The setup script creates a Python virtual environment named `.venv`, activates it, upgrades pip, and installs the dependencies listed in `requirements.txt`.

Activate the environment:

```bash
source .venv/bin/activate
```

Check the Python version:

```bash
python --version
```

The local development environment used for this project is Python 3.10.12.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service health |
| GET | `/count` | Number of pictures |
| GET | `/picture` | List all pictures |
| GET | `/picture/<id>` | Read one picture |
| POST | `/picture` | Create a picture |
| PUT | `/picture/<id>` | Update a picture |
| DELETE | `/picture/<id>` | Delete a picture |

## Run the Application

```bash
python -m flask --app app run --debug
```

## Run Tests

```bash
pytest
```
