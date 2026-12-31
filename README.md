# Gemini FastAPI Chatbot

A conversational AI chatbot built using **FastAPI, Google Gemini API, and MySQL**. The application supports multi-turn conversations, persistent chat history, and a simple web-based chat interface.

## Project Overview

This project integrates a Large Language Model (LLM) with a backend API and a relational database to build a chatbot that can maintain context across multiple conversations.

Unlike a basic chatbot that loses its conversation history when restarted, this application stores conversations and messages in MySQL, allowing users to revisit previous chats.

## Application Screenshots

### 1. Chatbot Interface
![Chatbot UI 1](screenshots/Chatbot-UI-01.png)

### 2. Conversation History
![Chatbot UI 2](screenshots/Chatbot-UI-02.png)

### 3. Multi-turn Conversation
![Chatbot UI 3](screenshots/Chatbot-UI-03.png)

## Features

- **AI-powered responses:** Generate answers using the Google Gemini API.
- **Multi-turn conversations:** Maintain conversational context across follow-up questions.
- **Persistent chat history:** Store user questions and AI responses in MySQL.
- **Multiple conversations:** Create separate chat sessions.
- **Conversation retrieval:** View and reopen previously saved conversations.
- **REST API:** Backend endpoints developed using FastAPI.
- **Web interface:** Simple frontend with a conversation sidebar and chat window.
- **Database integration:** SQLAlchemy ORM for database operations.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| AI Model | Google Gemini API |
| AI SDK | Google Gen AI SDK |
| Database | MySQL |
| ORM | SQLAlchemy |
| Database Driver | PyMySQL |
| Configuration | python-dotenv |
| Frontend | HTML, CSS, JavaScript |
| API Documentation | Swagger UI |

## Architecture

```text
             User
              |
              v
       Web Chat Interface
        (HTML/CSS/JS)
              |
              v
         FastAPI Backend
              |
       +------+------+
       |             |
       v             v
  Gemini API      MySQL
       |             |
       v             v
  AI Response    Conversations
       |          & Messages
       +------+------+
              |
              v
       Display Response
```

### Conversation Workflow

1. A user creates a new conversation.
2. FastAPI generates a conversation ID and stores it in MySQL.
3. The user submits a question through the web interface.
4. The backend retrieves the existing messages associated with that conversation.
5. Previous messages are passed as context to Gemini.
6. Gemini generates a response.
7. Both the user message and assistant response are stored in MySQL.
8. The response is displayed in the chat interface.

## Database Design

The application uses two relational tables:

**1. conversations**

Stores individual chat sessions.

| Column | Description |
|---|---|
| conversation_id | Primary key |
| title | Conversation title |
| created_at | Creation timestamp |

**2. messages**

Stores messages associated with each conversation.

| Column | Description |
|---|---|
| message_id | Primary key |
| conversation_id | Foreign key referencing conversations |
| role | Message sender: user or assistant |
| content | Message content |
| created_at | Message timestamp |

Relationship: One conversation can contain multiple messages (one-to-many).

## Project Structure

```text
FastAPI+Gemini/
│
├── main.py              # FastAPI application and API endpoints
├── database.py          # Database connection and session management
├── models.py            # SQLAlchemy ORM models
├── .env.example         # Environment variable template
├── .gitignore           # Excludes secrets and local files
│
└── static/
    └── index.html       # Chatbot frontend
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API availability |
| GET | `/ui` | Open chatbot interface |
| POST | `/conversations` | Create a new conversation |
| GET | `/conversations` | Retrieve all conversations |
| POST | `/ask?conversation_id={id}` | Submit a question to Gemini |
| GET | `/conversations/{conversation_id}/messages` | Retrieve conversation messages |

Interactive API documentation is available through FastAPI Swagger UI at `/docs`.

## Installation and Setup

### Prerequisites

- Python 3.10+
- MySQL Server
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/Shaheen-patan/gemini-fastapi-chatbot.git

cd gemini-fastapi-chatbot
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn google-genai python-dotenv sqlalchemy pymysql
```

### 4. Create the MySQL database

Open MySQL and execute:

```sql
CREATE DATABASE gemini_chatbot;
```

The application creates the required tables through SQLAlchemy when it starts.

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your own credentials:

```env
GEMINI_API_KEY=your_gemini_api_key

DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=gemini_chatbot
```

Never commit your actual `.env` file or expose API keys publicly.

### 6. Run the application

```bash
uvicorn main:app --reload
```

### 7. Access the application

- **Chatbot UI:** http://127.0.0.1:8000/ui
- **Swagger API Docs:** http://127.0.0.1:8000/docs
- **API Root:** http://127.0.0.1:8000/

## Key Learning Outcomes

Through this project, I gained practical experience with:

- Integrating an LLM API into a FastAPI backend.
- Building RESTful endpoints using FastAPI.
- Managing database connections and sessions using SQLAlchemy.
- Designing relational database tables and foreign-key relationships.
- Implementing persistent multi-turn conversation history.
- Passing previous conversation context to an LLM.
- Managing environment variables and application secrets.
- Connecting a JavaScript frontend with backend APIs.

## Future Enhancements

- Document-based question answering using Retrieval-Augmented Generation (RAG).
- Streaming AI responses.
- User authentication and conversation ownership.
- Improved error handling and logging.
- Automated tests for API and database operations.

## Author

**Shaheen Patan**

[GitHub Profile](https://github.com/Shaheen-patan)

---

*This project was developed as part of my hands-on learning journey in Generative AI, LLM integration, and AI application development.*