Problem: Prompt engineers and developers waste 2-3 hours per prompt iteration testing across multiple LLM endpoints (OpenAI GPT-4, Claude, local Llama3 via Ollama) manually copying results into spreadsheets to compare latency, cost, and quality; e.g., a small business owner optimizing a customer support prompt must test three endpoints sequentially, track token costs by hand, and still has no reliable way to know which model gives the best answer fastest for the lowest cost.

Who: AI prompt engineers, indie developers, and small business owners who need reliable AI outputs without enterprise API costs; e.g., Dylan Asdale, a nurse-turned-AI author building beginner-friendly AI tools who needs to compare local model performance against cloud APIs for his KDP marketing assets and automation scripts.

Today: They manually test prompts one endpoint at a time, copy-paste outputs into notes, track costs in spreadsheets, and make decisions based on incomplete data; e.g., spending 3 hours per prompt cycle, losing track of which model gave the best quality for the lowest cost, and risking inconsistent customer-facing AI outputs across different models.

Alternatives: 1) OpenAI Playground - great for quick tests but does not support local Ollama models, has no cost-per-token tracking, and locks users into OpenAI APIs with no local deployment option. 2) LangChain prompt templates - powerful for chaining but requires coding, has no built-in side-by-side latency/cost/quality comparison, and gives opaque local model performance data without additional configuration.

Why this wins: Single CLI command tests prompts across any OpenAI-compatible endpoint (OpenAI, Anthropic, Ollama, local LlamaCPP, etc.) side-by-side, outputs latency, cost-per-token, and quality metrics in a clear table, works completely locally with no API keys stored, and outputs results ready for copy-pasting into documentation or spreadsheets.

VERDICT: BUILD