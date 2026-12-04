# prompt-optimizer-cli

Python CLI that optimizes prompts for any OpenAI-compatible endpoint (including Ollama) with side-by-side latency, cost-per-token, and quality metric comparison.

## Usage

Copy-paste these commands to get started:

```bash
# Install
pip install -e .

# Quick start - compare a prompt across OpenAI and local Ollama
prompt-optimizer "Summarize this text: LLMs are transforming AI" --endpoints openai:gpt-4,ollama:llama3

# Output format options
prompt-optimizer "Your prompt here" --endpoints openai:gpt-4 --format table --output results.json
```

## Features

- Side-by-side comparison of latency, cost-per-token, and quality metrics across multiple endpoints
- Configurable OpenAI-compatible endpoints (OpenAI, Anthropic, Ollama, local LlamaCPP)
- No API keys stored on disk - prompts are passed via CLI or stdin
- Output results as JSON or table format for easy copy-pasting
- Configurable token counting and cost models

## Who this is for

Dylan Asdale is a registered nurse turned AI author and founder of ASDALE DYNAMICS, LLC (Indiana, formed Oct 2026). His book The Massive AI Manual and hub site dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never condescending. LLC focus: beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.