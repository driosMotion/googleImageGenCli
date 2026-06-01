# GoolgeImageCreation

CLI tool to generate images using Google's **Nano Banana** models (Gemini Flash Image) via the Gemini API.

---

## Quick start (5 minutes)

### 1. Open Terminal

Open **Terminal.app** on your Mac (or iTerm2, Warp, etc.).

### 2. Go to the project

```bash
cd /Users/pat/Documents/HermesProjects/GoolgeImageCreation
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

You should see `(.venv)` appear at the start of your prompt:

```
(.venv) pat@MacBook-Pro-3 GoolgeImageCreation %
```

If you skip this step, you'll get `zsh: command not found: goolge-img`.

### 4. Set your API key

Get a free key from https://aistudio.google.com/app/apikey, then:

```bash
export GEMINI_API_KEY="your...
```

### 5. Generate an image

```bash
goolge-img generate "A cyberpunk cat riding a unicycle through a neon city"
```

---

## Shortcut (so you never type the above again)

Run this once in Terminal to add a `gi` shortcut that does steps 2–3 automatically:

```bash
echo 'gi() { cd /Users/pat/Documents/HermesProjects/GoolgeImageCreation && source .venv/bin/activate && goolge-img "$@"; }' >> ~/.zshrc
source ~/.zshrc
```

Then from **any** Terminal window:

```bash
gi generate "A cyberpunk cat"
```

> **Note:** The shortcut only works in **new** Terminal windows after adding it to `~/.zshrc`. If you use an existing window, run `source ~/.zshrc` first.

---

## Usage

### Single image

```bash
gi generate "A cyberpunk city at night with neon lights"
```

### Multiple images with options

```bash
gi generate "Serene mountain lake" -n 4 -a 16:9 -r 2K -m gemini-3.1-flash-image
```

### All options

| Flag | Default | What it does |
|---|---|---|
| `-n, --count` | 1 | Number of images (1–8) |
| `-a, --aspect-ratio` | 1:1 | 14 ratios: 1:1, 16:9, 21:9, 4:3, etc. |
| `-r, --resolution` | model default | 512, 1K, 2K, or 4K |
| `-o, --output` | `./goolge-images/` | Where to save images |
| `-m, --model` | `gemini-3.1-flash-image` | Nano Banana model |
| `-k, --api-key` | env var | Override API key |
| `--format` | png | png or jpeg |
| `--person-generation` | allow | allow or dont_allow |
| `--list-models` | — | List Nano Banana models and exit |

### List available models

```bash
gi models
gi generate --list-models
```

### Batch from CSV

Create a CSV with a `prompt` column, then:

```bash
gi batch samples/prompts.csv --dry-run   # Preview first
gi batch samples/prompts.csv             # Generate
gi batch my-prompts.csv -o ./output -n 2 # Custom output, 2 per prompt
```

See `samples/prompts.csv` for an example with 10 rows showing the expected structure.

### Demo

```bash
gi demo
```

### Help

```bash
goolge-img --help
goolge-img generate --help
goolge-img batch --help
```

---

## Nano Banana Models

| Model ID | Name | Cost (1K img) | Max res | |
|---|---|---|---|---|
| `gemini-2.5-flash-image` | Nano Banana v1 | $0.039 | 1K | Cheapest |
| `gemini-3.1-flash-image` | Nano Banana 2 | $0.067 | 4K | **Recommended** |
| `gemini-3-pro-image` | Nano Banana Pro | $0.134 | 4K | Best quality |

See `docs/gemini-image-api-reference.md` for full pricing, aspect ratios, and 5,000-image cost estimates.

---

## Documentation

- `docs/gemini-image-api-reference.md` — Full reference: models, pricing, SDK response, limitations
- `samples/prompts.csv` — Example CSV for batch generation
- `config/example-config.yaml` — Configuration file template
