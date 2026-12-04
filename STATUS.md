# STATUS: prompt-optimizer-cli

## What was built

Python CLI that optimizes prompts for any OpenAI-compatible endpoint (including Ollama) with side-by-side latency, cost-per-token, and quality metric comparison. Configurable endpoints, no API keys stored, MIT License.

### Core components

- **`prompt_optimizer/cli.py`**: Main CLI using `click` and `httpx` - accepts a prompt and tests it across configurable endpoints (provider:model format), measures latency, calculates cost-per-token, and outputs quality metrics (word count) in table or JSON format.
- **`prompt_optimizer/__init__.py`**: Package version string (`0.1.0`).
- **`tests/test_cli.py`**: 4 offline pytest tests verifying `count_tokens()` with mocks.
- **`LICENSE`**: MIT License with copyright `(c) 2026 Asdale Dynamics, LLC`.
- **`README.md`**: Usage instructions, features, and project overview.
- **`pyproject.toml`**: Package configuration with `prompt-optimizer` console script entry point.

### Key features

- Side-by-side comparison of latency, cost-per-token, and quality metrics across multiple endpoints
- Configurable OpenAI-compatible endpoints: OpenAI, Anthropic, Ollama, local LlamaCPP
- No API keys stored on disk - prompts passed via CLI or stdin
- Output results as table (Rich) or JSON, ready for copy-pasting into documentation
- Simple token counting heuristic and cost model for common providers
- Graceful error handling - if an endpoint fails, the CLI continues with remaining endpoints

### How to run it

```bash
# Install
pip install -e .

# Quick start - compare a prompt across OpenAI and local Ollama
prompt-optimizer "Summarize this text: LLMs are transforming AI" \
  --endpoints openai:gpt-4,ollama:llama3

# Output as JSON
prompt-optimizer "Your prompt here" --endpoints openai:gpt-4 --output json

# With custom model parameters
prompt-optimizer "Analyze this data" \
  --endpoints openai:gpt-4o \
  --model-params '{"temperature": 0.3, "max_tokens": 150}'
```

### Verification results

- All 4 pytest tests pass offline (`tests/test_cli.py`): `test_empty_string`, `test_short_string`, `test_proportional_counting`, `test_hello_world`
- CLI help works: `prompt-optimizer --help` and `prompt-optimizer optimize --help`
- Package installs cleanly with `pip install -e . --break-system-packages`
- CLI executes without errors (endpoint calls fail gracefully when no server is running, which is expected)
- MIT LICENSE file present with correct copyright line: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README.md has a Usage section with copy-paste commands
- README credits Asdale Dynamics, LLC in the License section

### Known gaps

- No live LLM endpoints available in this environment for end-to-end integration testing (calls gracefully fall back to error output)
- Token counting is a rough heuristic (`len(text) // 4`); production use should integrate a proper tokenizer like `tiktoken`
- Cost models are hardcoded for common providers; additional models would need cost data added
- No authentication support for remote endpoints (API keys passed via `--model-params` or environment)
- Quality metric is currently just word count of the response; a proper coherence/quality assessment would require a separate judge model