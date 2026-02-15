# Python AI Agent

Build an AI Agent from scratch using LangChain with tools and memory.

## Features

- Claude and OpenAI GPT integration
- Custom tools (calculator, time, weather, etc.)
- Conversation memory
- Multiple prompt templates
- Interactive CLI interface

## Installation

```bash
pip install -r requirements.txt
```

## Setup

1. Copy `.env.example` to `.env`
2. Add your API keys:
   - `ANTHROPIC_API_KEY` for Claude
   - `OPENAI_API_KEY` for GPT

## Usage

```bash
python run_agent.py
```

Or with memory:
```bash
python agent_memory.py
```

## Available Tools

- Calculator (add, subtract, multiply, divide)
- Current time
- Weather information
- Wikipedia search

## Testing

```bash
pytest test_agent.py
```
