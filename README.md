# ai-playground

A personal playground for getting hands-on with the modern LLM stack:

- **LangChain** — prompts, models, chains, and tooling
- **Langfuse** — tracing, evaluation, and observability
- **LangGraph** — stateful, multi-step agent workflows
- **AI integration patterns** — exploring the best ways to embed AI into existing software

The goal is not to build a product, but to learn by doing: small, focused exercises that document what works (and what doesn't) when adding AI to real applications.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Setup

```sh
uv sync
```

Create a `.env` file in the project root with the keys you need:

```env
# DeepSeek (required for the current example)
DEEPSEEK_API_KEY=your-deepseek-api-key

# Langfuse (optional, enables tracing)
LANGFUSE_PUBLIC_KEY=pk-lf-...
LANGFUSE_SECRET_KEY=sk-lf-...
LANGFUSE_HOST=https://cloud.langfuse.com
```

## Running

```sh
uv run python -m ai_playground.main
```

## Examples

### `src/ai_playground/main.py`

Entrypoint that delegates to the current agent (`introduce.run()`).

### `src/ai_playground/agents/introduce.py`

A minimal introduction to LangChain's LCEL pipeline, traced with Langfuse:

1. Builds a `PromptTemplate` that asks the model to extract a name, years of experience, and a recommended role from an introductory text.
2. Connects it to `ChatDeepSeek` (temperature `0`, `deepseek-flash` model) with the `|` operator.
3. Invokes the chain with a Langfuse `CallbackHandler` and prints the response.

## Roadmap

- [x] LangChain: prompt template + chat model chain
- [x] Langfuse: tracing and evaluation of chains
- [ ] LangGraph: stateful agents and workflows
- [ ] Integration patterns: best practices for adding AI to existing software

## Development

Formatting uses Black and isort (included as dependencies):

```sh
uv run black .
uv run isort .
```
