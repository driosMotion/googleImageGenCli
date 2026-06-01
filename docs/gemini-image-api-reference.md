# Google Gemini Image Generation — API Reference

> **Project:** GoolgeImageCreation
> **Last updated:** 2026-05-31
> **Note:** Pricing and model availability change frequently. Verify against
> [Google AI Studio pricing page](https://ai.google.dev/pricing) before relying on this for production.

---

## 1. Available Models

### Gemini Models (Native Image Generation)

| Model ID | Description | Image Gen Support | Status |
|---|---|---|---|
| `gemini-2.0-flash-exp` | Gemini 2.0 Flash Experimental — supports native image generation via Imagen 3 built-in | ✅ Yes | Experimental |
| `gemini-2.0-flash-001` | Gemini 2.0 Flash Stable | ✅ Yes (may be region-dependent) | Stable |

### Nano Banana (Gemini Flash Image) — Image Generation & Editing

Nano Banana is Google's codename for its purpose-built image generation & editing models built on the Gemini Flash architecture.

| Model ID | Codename | Description | Status |
|---|---|---|---|
| `gemini-2.5-flash-image` | **Nano Banana** (v1) | Image generation & editing model. Went viral for turning selfies into 3D figurines. | Stable |
| `gemini-3.1-flash-image` | **Nano Banana 2** | Faster generation, high-volume production use cases. 512px to 4K resolution, 14 aspect ratios. | Stable |
| `gemini-3-pro-image` | **Nano Banana Pro** | State-of-the-art, built on Gemini 3 Pro. Highest-fidelity native image creation. | Stable |

### Other Gemini Models (Text-Only)

| Model ID | Description | Status |
|---|---|---|
| `gemini-2.0-flash-lite` | Faster, lower cost variant of Flash | Stable |
| `gemini-2.5-flash` | Latest reasoning-capable Flash model | Stable |
| `gemini-2.5-pro` | Max reasoning & multimodal | Stable |

### Imagen Models (Vertex AI / Dedicated API)

| Model ID | Description | Status |
|---|---|---|
| `imagen-3.0-generate-001` | High-quality text-to-image generation | GA |
| `imagen-3.0-fast-001` | Faster, lower-cost variant | GA |
| `imagen-3.0-capability-001` | Capability-focused variant | GA |

**Note:** Imagen models are typically accessed via Vertex AI, not the standard Gemini API.
The GoolgeImageCreation CLI focuses on the Gemini API (`google-genai` SDK).

---

## 2. Parameters (Gemini Native Image Generation)

### Prompt Parameters

| Parameter | Type | Default | Description |
|---|---|---|---|
| `prompt` | `string` | (required) | Text description of the image to generate |
| `count` | `int` | `1` | Number of images to generate (1–8) |
| `aspect_ratio` | `string` | `"1:1"` | One of: `1:1`, `3:4`, `4:3`, `9:16`, `16:9` |
| `person_generation` | `string` | `"allow"` | `"allow"` or `"dont_allow"` |

### Generation Config Parameters (via `google-genai` SDK)

When using `GenerateContentConfig`, these can be set:

| Parameter | Type | Description |
|---|---|---|
| `response_modalities` | `list[str]` | `["TEXT", "IMAGE"]` — enables image output |
| `candidate_count` | `int` | Number of response candidates (1–8) |
| `temperature` | `float` | Controls randomness (0.0–2.0, default: 1.0) |
| `top_p` | `float` | Nucleus sampling parameter |
| `top_k` | `int` | Top-k sampling parameter |
| `max_output_tokens` | `int` | Max tokens in the response |

### Output Parameters

| Parameter | Type | Description |
|---|---|---|
| `mime_type` | `string` | `"image/png"` or `"image/jpeg"` |
| `output_format` | `string` | How to save: PNG or JPEG |
| `include_safety_annotations` | `bool` | Whether to return safety metadata |

### Safety Settings

| Setting | Values | Description |
|---|---|---|
| `harm_category_hate_speech` | `BLOCK_ONLY_HIGH`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_LOW_AND_ABOVE` | Hate speech filter |
| `harm_category_harassment` | Same as above | Harassment filter |
| `harm_category_sexual` | Same as above | Sexual content filter |
| `harm_category_dangerous` | Same as above | Dangerous content filter |

---

## 3. CLI Usage (GoolgeImageCreation)

### Basic usage

```bash
# Set your API key
export GEMINI_API_KEY="your-key-here"

# Generate an image
goolge-img generate "A cyberpunk city at night with neon lights"

# Generate 4 images with 16:9 aspect ratio
goolge-img generate "A serene mountain landscape" -n 4 -a 16:9

# Output to a specific directory
goolge-img generate "Fantasy castle" -o ./my-images

# Use a different model
goolge-img generate "Abstract art" -m gemini-2.0-flash-001

# List available models
goolge-img models
goolge-img models --list-all   # (requires API key)

# Run a demo
goolge-img demo

# See full help
goolge-img generate --help
```

### Config file

Create `~/.goolge-img/config.yaml`:

```yaml
# GoolgeImageCreation configuration
api_key: "your-gemini-api-key"       # or use GEMINI_API_KEY env var
default_model: "gemini-2.0-flash-exp"
default_count: 1
default_aspect_ratio: "1:1"
default_output_dir: "./goolge-images"
image_format: "png"                   # png or jpeg
person_generation: "allow"
```

---

## 4. Pricing

> ⚠️ **Pricing is subject to change.** Always verify at [ai.google.dev/pricing](https://ai.google.dev/pricing).

### Gemini 2.0 Flash (as of early 2026)

| Component | Price |
|---|---|
| **Input tokens** (text + image) | $0.10 / 1M tokens |
| **Output tokens** (text) | $0.40 / 1M tokens |
| **Output images** (via Gemini Flash) | ~$0.15–$0.20 per image |
| **Context caching** | $0.025 / 1M tokens (1h) |

### Imagen 3 on Vertex AI (as of early 2026)

| Resolution | Price per image |
|---|---|
| Standard (1024×1024) | $0.04 |
| High quality | $0.08 |
| Upscaled (4K+) | $0.12 |

### Free Tier

Google AI Studio (Gemini API) offers a **free tier** with rate limits:

| Tier | Limit |
|---|---|
| Free (Gemini Flash) | 1,500 requests/day |
| Free (Gemini Pro) | 50 requests/day |
| Pay-as-you-go | No hard cap, billed per token/image |

---

## 5. Authentication

1. Go to [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Click **Create API Key**
3. Copy the key and set it as an environment variable:

```bash
export GEMINI_API_KEY="your-api-key-here"
```

Or add it to `~/.goolge-img/config.yaml` (see config section above).

---

## 6. Response Format (SDK)

### `google-genai` SDK response structure

```
GenerateContentResponse
├── candidates[0]
│   ├── content
│   │   ├── parts[]
│   │   │   ├── Part(text="Generated caption")
│   │   │   └── Part(inline_data=Blob(mime_type="image/png", data=bytes))
│   │   └── role: "model"
│   ├── finish_reason: STOP / MAX_TOKENS / SAFETY / RECITATION
│   ├── safety_ratings[]
│   │   └── SafetyRating(category, probability, blocked)
│   └── token_count
├── prompt_feedback
│   └── SafetyRating[]
└── usage_metadata
    ├── prompt_token_count
    ├── candidates_token_count
    └── total_token_count
```

---

|## 7. Limitations & Known Issues

- **Gemini 2.0 Flash (Exp)** is experimental — quality and availability may vary
- Image output is limited to **8 images per request**
- **Person generation** may be region-restricted
- The model may refuse certain prompts due to safety filters
- Generated images have a **maximum resolution** of ~1024×1024 (varies by aspect ratio)
- The `google-genai` SDK is newer than `google-generativeai` — some features may differ
- **Gemini Nano** (`gemini-nano-1`, `gemini-nano-2`) is a separate on-device text-only model, NOT related to Nano Banana. Do not confuse them.
- **Nano Banana** models (`gemini-2.5-flash-image`, `gemini-3.1-flash-image`, `gemini-3-pro-image`) DO support image generation and editing

---

## 8. Useful Links

- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Docs](https://ai.google.dev/gemini-api/docs)
- [Gemini Image Generation Guide](https://ai.google.dev/gemini-api/docs/image-generation)
- [Google Gen AI Python SDK](https://github.com/googleapis/python-genai)
- [Pricing](https://ai.google.dev/pricing)
- [Safety Settings](https://ai.google.dev/gemini-api/docs/safety-settings)
