"""CLI for prompt optimization side-by-side comparison."""

import time
import json
import click
import httpx
PROVIDER_COST_PER_1K = {
    "openai:gpt-4": {"input": 0.03, "output": 0.06},
    "openai:gpt-4o": {"input": 0.005, "output": 0.015},
    "anthropic:claude-3-opus": {"input": 0.015, "output": 0.075},
    "anthropic:claude-3-sonnet": {"input": 0.003, "output": 0.015},
    "ollama:llama3": {"input": 0.0, "output": 0.0},
    "local:llama3": {"input": 0.0, "output": 0.0},
}


def count_tokens(text: str) -> int:
    """Rough token count - roughly 1 token approx 4 characters for English."""
    return max(len(text) // 4, 1)
def call_endpoint(endpoint_url: str, prompt: str, model_params: dict | None = None) -> dict:
    """Call an OpenAI-compatible endpoint and return response with timing/cost data."""
    start = time.time()
    client = httpx.Client(timeout=60.0)
    try:
        response = client.post(
            endpoint_url,
            json={"messages": [{"role": "user", "content": prompt}], **(model_params or {})},
        )
        elapsed = time.time() - start
        response.raise_for_status()
        data = response.json()
        content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        input_tokens = data.get("usage", {}).get("prompt_tokens", count_tokens(prompt))
        output_tokens = data.get("usage", {}).get("completion_tokens", count_tokens(content))
        ep = model_params.get("_endpoint", "unknown") if model_params else "unknown"
        return {
            "success": True,
            "content": content,
            "latency": elapsed,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "input_cost": input_tokens * PROVIDER_COST_PER_1K.get(ep, {}).get("input", 0),
            "output_cost": output_tokens * PROVIDER_COST_PER_1K.get(ep, {}).get("output", 0),
        }
    except Exception as e:
        elapsed = time.time() - start
        return {"success": False, "error": str(e), "latency": elapsed}
def _build_endpoint_url(provider: str, model: str) -> str:
    """Build the API endpoint URL for a given provider/model."""
    if provider == "ollama":
        return f"http://localhost:11434/api/chat"
    if provider == "local":
        return "http://localhost:8080/v1/chat/completions"
    if provider == "openai":
        return "https://api.openai.com/v1/chat/completions"
    if provider == "anthropic":
        return "https://api.anthropic.com/v1/messages"
    return f"http://localhost:11434/api/chat"


@click.group()
def cli():
    """prompt-optimizer-cli - Optimize prompts for any OpenAI-compatible endpoint."""
    pass


@cli.command()
@click.argument("prompt", required=False)
@click.option(
    "--endpoints",
    multiple=True,
    default=["openai:gpt-4"],
    help="Endpoints to test in provider:model format (e.g., openai:gpt-4, ollama:llama3).",
)
@click.option(
    "--model-params",
    default="{}",
    help="JSON dict of model parameters (temperature, max_tokens, etc.).",
)
@click.option(
    "--output",
    type=click.Choice(["table", "json"]),
    default="table",
    help="Output format.",
)
def optimize(prompt, endpoints, model_params, output):
    """Compare a prompt across multiple LLM endpoints side-by-side."""
    if not prompt:
        click.echo("Enter prompt (or pipe via stdin):")
        prompt = click.get_text_stream("stdin").read().strip()
    if not prompt:
        raise click.BadParameter("Prompt is required", param="prompt")

    model_params = json.loads(model_params)
    endpoint_list = [e.strip() for e in endpoints]

    click.echo(f"Testing prompt across {len(endpoint_list)} endpoints...\n")

    results = []
    for ep in endpoint_list:
        parts = ep.split(":", 1)
        if len(parts) != 2:
            click.echo(f"Skipping invalid endpoint format: {ep}")
            continue
        provider, model = parts
        url = _build_endpoint_url(provider, model)
        result = call_endpoint(url, prompt, model_params)
        result["endpoint"] = ep
        results.append(result)

    table_data = []
    for r in results:
        if r["success"]:
            total_cost = r.get("input_cost", 0) + r.get("output_cost", 0)
            quality_metric = len(r["content"].split())
            table_data.append(
                {
                    "Endpoint": r["endpoint"],
                    "Latency(s)": f"{r['latency']:.2f}",
                    "Input tokens": r["input_tokens"],
                    "Output tokens": r["output_tokens"],
                    "Cost ($)": f"{total_cost:.4f}",
                    "Quality (words)": quality_metric,
                    "Response": (r["content"][:80] + "...") if r["content"] else "",
                }
            )
        else:
            table_data.append(
                {
                    "Endpoint": r["endpoint"],
                    "Latency(s)": f"{r['latency']:.2f}",
                    "Error": r.get("error", "unknown"),
                }
            )

    if output == "json":
        clean = []
        for d in table_data:
            clean.append({k: v for k, v in d.items() if k != "Response"})
        click.echo(json.dumps(clean, indent=2))
    else:
        from rich.table import Table
        from rich.console import Console

        console = Console(width=120)
        table = Table(title="Prompt Optimization Comparison")
        table.add_column("Endpoint", style="cyan", min_width=20)
        table.add_column("Latency(s)", style="magenta", min_width=12)
        table.add_column("Input tokens", style="green", min_width=12)
        table.add_column("Output tokens", style="green", min_width=12)
        table.add_column("Cost ($)", style="yellow", min_width=12)
        table.add_column("Quality (words)", style="blue", min_width=14)
        table.add_column("Response", style="white", min_width=60)

        for row in table_data:
            table.add_row(
                row.get("Endpoint", ""),
                row.get("Latency(s)", ""),
                row.get("Input tokens", ""),
                row.get("Output tokens", ""),
                row.get("Cost ($)", ""),
                row.get("Quality (words)", ""),
                row.get("Response", ""),
            )

        console.print(table)


if __name__ == "__main__":
    cli()