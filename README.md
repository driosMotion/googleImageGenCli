# GoolgeImageCreation

CLI tool to generate images via the Google Gemini API.

## Installation

```bash
# Clone and cd into the project
cd /Users/pat/Documents/HermesProjects/GoolgeImageCreation

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install in editable mode
pip install -e ".[dev]"
```

## Setup

Set your Gemini API key:

```bash
export GEMINI_API_KEY="your-api-key-here"
```

Or create a config file at `~/.goolge-img/config.yaml`:

```yaml
api_key: "your-api-key-here"
default_model: "gemini-2.0-flash-exp"
```

Get an API key from: https://aistudio.google.com/app/apikey

## Usage

```bash
# Generate a single image
goolge-img generate "A cat riding a unicycle through a neon city"

# Generate 4 images in 16:9
goolge-img generate "Serene mountain lake at sunset" -n 4 -a 16:9

# Save to custom directory
goolge-img generate "Fantasy castle" -o ./output

# List models
goolge-img models

# Run demo
goolge-img demo

# Help
goolge-img --help
goolge-img generate --help
```

## Documentation

See `docs/gemini-image-api-reference.md` for a full reference on:
- Available models
- All parameters
- Pricing
- SDK response structure
- Limitations
