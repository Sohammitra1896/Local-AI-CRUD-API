# Local AI-Powered CRUD API

A backend application built using FastAPI, SQLite, SQLAlchemy, and Ollama. It supports CRUD operations and uses a locally running Llama model to answer questions and store conversation history.

## Features
- Create, read, update, and delete records.
- Local AI integration using Ollama and Llama 3.2.
- AI question-and-answer endpoint.
- Persistent conversation history using SQLite.
- Interactive Swagger API documentation.
- Linux background service using systemd.
- Automatic service restart and startup on boot.

## Technology Stack
- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Ollama
- Llama 3.2 (1B)
- Uvicorn
- Linux systemd

## API Endpoints

### Records
| Method | Endpoint | Description |
|---|---|---|
| POST | /records/ | Create a record |
| GET | /records/ | Retrieve all records |
| GET | /records/{record_id} | Retrieve one record |
| PUT | /records/{record_id} | Update a record |
| DELETE | /records/{record_id} | Delete a record |

### Local AI
| Method | Endpoint | Description |
|---|---|---|
| POST | /ai/ask | Ask the local AI |
| GET | /ai/history | Retrieve conversation history |
| DELETE | /ai/history/{conversation_id} | Delete a conversation |

## Installation

1. Install Python 3 and Ollama.
2. Download the model using: ollama pull llama3.2:1b
3. Create a virtual environment: python3 -m venv venv
4. Activate it: source venv/bin/activate
5. Install dependencies: pip install -r requirements.txt
6. Start the API: uvicorn app.main:app --host 0.0.0.0 --port 8000

Ensure Ollama is running and accessible at the URL configured in app/ollama_client.py.

## API Documentation

Open /docs on the running API server to access Swagger UI.

## Linux systemd Service

Start: sudo systemctl start local-ai-api

Stop: sudo systemctl stop local-ai-api

Restart: sudo systemctl restart local-ai-api

Check status: sudo systemctl status local-ai-api

View logs: sudo journalctl -u local-ai-api -n 30 --no-pager

## Database

SQLite stores application records and AI conversations, including their questions, answers, and timestamps.

## Future Improvements
- Authentication and authorization.
- Automated API testing.
- Improved AI response validation.
- Pagination and filtering.
- Production deployment and monitoring.

## Author

Developed as a Local AI-Powered CRUD API project using FastAPI and Ollama.
