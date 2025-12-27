# Simple Agent

A project demonstrating how to build an agent from scratch with tool calls.

## Overview

This project provides implementations of AI agents using different providers (Claude, OpenAI, and Gemini) that can interact with tools to perform tasks. It's designed to help you understand the fundamentals of building agentic systems with function calling capabilities.

## Features

- **Multiple Provider Support**: Implementations for Claude (Anthropic), OpenAI, and Google Gemini
- **Tool Calling**: Agents can use tools to interact with the file system and perform actions
- **From Scratch Implementation**: Learn how agents work under the hood

## Project Structure

```
simple-agent/
├── main_claude.py      # Claude/Anthropic implementation
├── main_openai.py      # OpenAI implementation
├── main_gemini.py      # Google Gemini implementation
├── file_tools.py       # File system tool implementations
├── pyproject.toml      # Project dependencies
└── README.md           # This file
```

## Getting Started

1. Install dependencies using [uv](https://docs.astral.sh/uv/):
   ```bash
   uv sync
   ```

2. Set up your API keys as environment variables:
   ```bash
   export ANTHROPIC_API_KEY=your_key_here
   export OPENAI_API_KEY=your_key_here
   export GOOGLE_API_KEY=your_key_here
   ```

3. Run the agent with your preferred provider:
   ```bash
   uv run main_claude.py
   # or
   uv run main_openai.py
   # or
   uv run main_gemini.py
   ```

## How It Works

The agents in this project demonstrate the core loop of an agentic system:

1. **User Input**: The agent receives a task or question
2. **Tool Selection**: The agent decides which tools (if any) to use
3. **Tool Execution**: The selected tools are executed with appropriate parameters
4. **Response Generation**: The agent synthesizes the results into a coherent response

## Learning Goals

This project helps you understand:
- How to structure tool definitions for different AI providers
- Implementing the agent loop (input → tool call → execution → response)
- Handling different provider APIs and their function calling formats
- Building reusable tools that agents can leverage

## License

MIT
