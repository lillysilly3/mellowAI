# MellowAI

A CLI AI coding agent powered by Google Gemini. Give it a natural language prompt and it will autonomously read, write, and run code in a sandboxed working directory to complete the task.

## Features

- Natural language prompts from the command line
- Autonomous multi-step reasoning with up to 20 iterations
- Function calling tools: list files, read files, write files, run Python files
- Sandboxed working directory to prevent access outside the project
- Verbose mode to inspect every function call and token usage

## How It Works

MellowAI sends your prompt to Gemini, which responds with a plan and a series of function calls. Each function is executed locally and the result is fed back to the model. This loop continues until Gemini produces a final text response with no more function calls.

**Available Tools**

| Tool              | Description                                   |
|-------------------|-----------------------------------------------|
| `get_files_info`  | List files and directories with sizes         |
| `get_file_content`| Read the contents of a file                   |
| `write_file`      | Write or overwrite a file                     |
| `run_python_file` | Execute a Python file with optional arguments |

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager
- [Gemini API key](https://aistudio.google.com/apikey)

## Getting Started

```bash
git clone https://github.com/lillysilly3/mellowAI.git
cd mellowAI
uv sync
cp .env.example .env   # add your Gemini API key to .env
uv run python main.py "your prompt here" --verbose
```

## Project Structure

```
mellowAI/
├── functions/
│   ├── get_file_content.py   # Read file contents
│   ├── get_files_info.py     # List directory contents
│   ├── run_python_file.py    # Execute Python files
│   └── write_file.py         # Write files
├── tests/
│   ├── test_get_file_content.py
│   ├── test_get_files_info.py
│   ├── test_run_python_file.py
│   └── test_write_file.py
├── calculator/               # Sample project for the agent to work on
├── main.py                   # Entry point and agent loop
├── call_function.py          # Function call dispatcher
├── prompts.py                # System prompt
├── config.py                 # Configuration constants
├── .env.example              # Environment variable template
├── pyproject.toml
└── uv.lock
```

## What I Explored

- **Gemini API** — Using Google's `google-genai` SDK to send prompts and handle responses
- **Function calling** — Defining tool schemas and letting the model decide when and how to call them
- **Agentic loop** — Building a multi-step reasoning loop where model output drives the next action
- **Sandboxing** — Restricting file access to a working directory using path validation
- **CLI design** — Parsing arguments with `argparse` and supporting flags like `--verbose`

## Future Ideas

- Multi-turn conversation mode
- Configurable working directory via CLI argument
- Support for more languages beyond Python
- Web search tool
- Token usage summary at the end of each run

## Acknowledgments

This project was built as part of the [Boot.dev](https://boot.dev) curriculum.
