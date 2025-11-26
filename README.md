# AI Chat Agent

Production-ready chat application with an AI agent backend powered by FastAPI and Model Context Protocol (MCP) tools.

## Architecture

- **Backend**: FastAPI + PostgreSQL + OpenAI + MCP tools
- **Frontend**: React Native (Expo)
- **Tools**: Database queries, HTTP API calls
- **Evaluation**: Built-in eval framework for agent behavior

## Features

- Real-time chat with AI agent
- Tool-augmented responses via MCP
- Session persistence in PostgreSQL
- Clean separation of concerns (API, agent, tools, database)
- Automated evaluation scripts
- Docker-based deployment

## Project Structure

```
ai-chat-agent/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app
│   │   ├── core/                # Config & security
│   │   ├── db/                  # Database models & session
│   │   ├── schemas/             # Pydantic models
│   │   ├── agents/              # AI agent & MCP client
│   │   │   └── tools/           # MCP tools (postgres, http)
│   │   ├── routes/              # API endpoints
│   │   ├── evals/               # Evaluation framework
│   │   └── tests/               # API tests
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── app/
│   │   ├── screens/             # Chat screen
│   │   ├── components/          # UI components
│   │   ├── hooks/               # useChat hook
│   │   └── services/            # API client
│   ├── package.json
│   └── app.json
├── docker-compose.yml
├── .env.example
└── README.md
```

## Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- OpenAI API key

## Quick Start

### 1. Environment Setup

```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### 2. Run with Docker

```bash
docker-compose up -d
```

The backend will be available at `http://localhost:3001`

### 3. Run Backend Locally (Alternative)

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 3001
```

### 4. Run Frontend

```bash
cd frontend
npm install
npx expo start
```

## API Endpoints

### Health Check
```
GET /health
```

### Chat
```
POST /api/chat
{
  "message": "Hello",
  "session_id": "optional-session-id"
}
```

## MCP Tools

### Postgres Tool
Safe read-only database queries on whitelisted tables:
- `messages`
- `chat_sessions`

### HTTP Tool
Call external APIs with safety constraints:
- GET and POST only
- Timeout protection
- Error handling

## Running Evaluations

```bash
cd backend
python -m app.evals.run_evals
```

This runs the agent against test cases in `app/evals/datasets/small_eval_set.jsonl` and reports:
- Pass/fail rate
- Average latency
- Response quality metrics

## Running Tests

```bash
cd backend
pytest app/tests/
```

## Configuration

All configuration is done via environment variables (see `.env.example`):

- `DATABASE_URL`: PostgreSQL connection string
- `OPENAI_API_KEY`: Your OpenAI API key
- `ALLOWED_ORIGINS`: CORS origins (use `*` for development)

## Development

### Adding New Tools

1. Create a new tool file in `backend/app/agents/tools/`
2. Register it in `backend/app/agents/base_agent.py`
3. Update agent prompt to use the tool

### Extending the Agent

The agent in `backend/app/agents/base_agent.py` can be extended with:
- Different LLM providers
- More sophisticated tool calling logic
- Multi-step reasoning
- Memory systems

## Production Considerations

- Replace basic auth in `core/security.py` with proper JWT
- Add rate limiting
- Implement proper logging and monitoring
- Use environment-specific configs
- Add database migrations with Alembic
- Implement input validation and sanitization

## License

MIT

