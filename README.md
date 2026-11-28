# 🍳 Quick Eats

A LangChain-based AI agent that looks at a **photo of your ingredients** and suggests **recipes** you can make with them. It uses a vision-capable LLM to understand the image and a web-search tool to find real, up-to-date recipe ideas.

## How it works

```
Image of ingredients
        │
        ▼
 image_decoder.py  ──►  encodes the image as a base64 data URL
        │
        ▼
     main.py       ──►  builds a message (image + chef prompt) and calls the agent
        │
        ▼
 LangChain agent   ──►  OpenAI model (gpt-5-nano) + system prompt
        │                      │
        │                      └── may call ──►  tools.py (Tavily web search)
        ▼
  Recipe suggestions printed to the terminal
```

## Project structure

| File | Purpose |
|------|---------|
| `main.py` | Entry point. Creates the agent, asks you to pick an image, sends it to the agent, prints the answer. |
| `image_decoder.py` | Helpers to choose an image file, convert it to a data URL, and build the multimodal message. |
| `prompt.py` | `SYSTEM_PROMPT` (agent behaviour) and `CHEF_PROMPT` (the user-side instruction sent with the image). |
| `tools.py` | Defines the `web_search` tool, backed by the Tavily API. |
| `pyproject.toml` / `uv.lock` | Dependencies, managed with [uv](https://github.com/astral-sh/uv). |
| `.python-version` | Python version used by the project. |

## Tech stack

- **Python**
- **LangChain** (`create_agent`) for the agent loop
- **OpenAI** (`gpt-5-nano`) as the vision + reasoning model
- **Tavily** for web search
- **python-dotenv** for loading API keys
- **uv** for dependency management

## Getting started

### 1. Prerequisites

- Python (see `.python-version`)
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- An [OpenAI API key](https://platform.openai.com/api-keys)
- A [Tavily API key](https://app.tavily.com/)

### 2. Clone and install

```bash
git clone https://github.com/MKisKrazy/quick_eats.git
cd quick_eats
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_key_here
TAVILY_API_KEY=your_tavily_key_here
```

> ⚠️ Never commit your `.env` file. It is already covered by `.gitignore`.

### 4. Run

```bash
uv run main.py
```

A file picker opens → choose a photo of your ingredients → the agent prints recipe suggestions.

## Example

**Input:** a photo of tomatoes, eggs, onions and bread
**Output:** a few recipe ideas (e.g. shakshuka, tomato omelette) with ingredients and steps

## Roadmap

- [ ] Streamlit web UI (upload image, view recipes in the browser)
- [ ] Dietary filters (vegetarian, vegan, allergies)
- [ ] Chat follow-ups ("make it spicier", "what can I swap for eggs?")
- [ ] Save favourite recipes
- [ ] Structured output (ingredients list, steps, cook time)

## Contributing

Issues and pull requests are welcome.

## License

No license specified yet. Consider adding one (e.g. MIT).
