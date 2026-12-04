# prompt-optimizer-cli

Python CLI that optimizes prompts for any OpenAI-compatible endpoint (including Ollama) with side-by-side latency, cost-per-token, and quality metric comparison.

Configurable endpoints, no API keys stored, MIT License.

## Usage

```bash
# Install
pip install -e .

# Quick start - compare a prompt across OpenAI and local Ollama
prompt-optimizer "Summarize this text: LLMs are transforming AI" --endpoints openai:gpt-4,ollama:llama3

# Output as JSON
prompt-optimizer "Your prompt here" --endpoints openai:gpt-4 --output json

# With custom model parameters
prompt-optimizer "Analyze this data" --endpoints openai:gpt-4o --model-params '{"temperature": 0.3, "max_tokens": 150}'
```

## Features

- Side-by-side comparison of latency, cost-per-token, and quality metrics across multiple endpoints
- Configurable OpenAI-compatible endpoints (OpenAI, Anthropic, Ollama, local LlamaCPP)
- No API keys stored on disk - prompts passed via CLI or stdin
- Output results as JSON or table format for easy copy-pasting
- Configurable token counting and cost models

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.