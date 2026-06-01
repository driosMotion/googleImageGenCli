# Google Nano Banana — API Reference

> **Project:** GoolgeImageCreation
> **Last updated:** 2026-06-01
> **Pricing verified against:** [ai.google.dev/pricing](https://ai.google.dev/pricing) (2026-05-29 UTC)
> **Models verified against:** [ai.google.dev/gemini-api/docs/image-generation](https://ai.google.dev/gemini-api/docs/image-generation)
>
> ⚠️ Pricing and model availability change frequently. Verify before relying on this for production.

---

## 1. Nano Banana Models

Nano Banana is Google's official codename for its native image generation & editing models on the Gemini API. There are three tiers:

### Nano Banana v1 — `gemini-2.5-flash-image`

**The budget workhorse.** Based on Gemini 2.5 Flash. Fast, cheap, and good for simple prompts where you don't need fancy aspect ratios or high resolution.

| What | Detail |
|---|---|
| Cost (1K image) | **$0.039/image** — cheapest option |
| Max resolution | 1024×1024 (1K) — only 1:1 ratio |
| Best for | Bulk generation, thumbnails, icons, quick prototypes, cost-sensitive projects |
| Not good for | Wide/panoramic images, high detail, character consistency |

### Nano Banana 2 — `gemini-3.1-flash-image` ⭐ **Recommended**

**The default.** Based on Gemini 3.1 Flash. Best balance of speed, quality, and price. Supports all 14 aspect ratios, up to 4K resolution, and Google Search/Maps grounding.

| What | Detail |
|---|---|
| Cost (1K image) | **$0.067/image** — great value |
| Max resolution | 4096×4096 (4K) — 14 aspect ratios |
| Best for | Most use cases: social media, posters, concept art, batch production |
| Extra features | Google Search grounding (knowledge-aware images), 512px (0.5K) option for ultra-cheap thumbnails |
| Grounding | Can include real-world knowledge from Google Search in generated images |

### Nano Banana Pro — `gemini-3-pro-image`

**The premium option.** Based on Gemini 3 Pro. Highest fidelity, best for photorealistic output, character consistency across multiple images, and production-quality assets.

| What | Detail |
|---|---|
| Cost (1K image) | **$0.134/image** — premium tier |
| Max resolution | 4096×4096 (4K) — 14 aspect ratios |
| Best for | Photorealistic portraits, brand assets, character-driven scenes, high-quality marketing |
| Extra features | Character consistency across images (up to 5 reference images), object inclusion, highest detail preservation |

---

### Which model does gemini.google.com use?

The Gemini web app (https://gemini.google.com) doesn't publicly document which specific backend model it uses for image generation. Google typically routes web traffic to their latest stable image model without naming it to users. Based on the API docs, **Nano Banana 2 (`gemini-3.1-flash-image`)** is the recommended default for the Gemini API, and it's likely what powers the web experience for most users, with potential fallback to Nano Banana Pro for higher-quality requests.

**Bottom line:** For your own projects, start with Nano Banana 2. Switch to v1 if cost is critical, or to Pro if you need maximum quality and character consistency.

---

### Capabilities (all three)

- Text-to-image generation
- Image editing (text + image input → new image)
- Multi-turn conversational editing (chat sessions)
- Safety filters with configurable thresholds

### Gemini 3 models additionally support

- Google Search grounding (in-image knowledge)
- Google Maps grounding
- Character consistency (up to 4-5 reference images)
- Object/character inclusion in generated scenes

---

## 2. Resolutions & Aspect Ratios

### Supported resolutions

| Resolution | Pixel size | Nano Banana v1 | Nano Banana 2 | Nano Banana Pro |
|---|---|---|---|---|
| 512 (0.5K) | 512×512 | ❌ | ✅ | ❌ |
| 1K | 1024×1024 | ✅ (max) | ✅ | ✅ |
| 2K | 2048×2048 | ❌ | ✅ | ✅ |
| 4K | 4096×4096 | ❌ | ✅ | ✅ |

### Supported aspect ratios (Nano Banana 2 & Pro)

All 14 ratios: `1:1`, `1:4`, `1:8`, `2:3`, `3:2`, `3:4`, `4:1`, `4:3`, `4:5`, `5:4`, `8:1`, `9:16`, `16:9`, `21:9`

Nano Banana v1 (`gemini-2.5-flash-image`) supports `1:1` only (1024×1024 max).

---

## 3. Pricing

> ⚠️ All prices in USD. Verify at [ai.google.dev/pricing](https://ai.google.dev/pricing).

### Nano Banana — `gemini-2.5-flash-image`

| Tier | Input (per 1M tokens) | Output (per image) |
|---|---|---|
| Standard | $0.30 (text/image) | **$0.039** (1024×1024, 1290 tokens @ $30/1M) |
| Batch | $0.15 (text/image) | **$0.0195** |
| Flex | $0.15 (text/image) | **$0.0195** |
| Priority | $0.54 (text/image) | **$0.0702** |

### Nano Banana 2 — `gemini-3.1-flash-image`

| Tier | Input (per 1M tokens) | Output text (per 1M tokens) | Output images (per 1M tokens) |
|---|---|---|---|
| Standard | $0.50 (text/image) | $3.00 | **$60.00** |

Per-image pricing on Standard tier (by resolution):

| Resolution | Tokens per image | Cost per image |
|---|---|---|
| 512px (0.5K) | 747 | **$0.045** |
| 1024px (1K) | 1120 | **$0.067** |
| 2048px (2K) | 1680 | **$0.101** |
| 4096px (4K) | 2520 | **$0.151** |

| Tier | Input (per 1M tokens) | Output text (per 1M tokens) | Output images |
|---|---|---|---|
| Batch | $0.25 (text/image) | $1.50 | $30.00/1M ($0.034 @ 1K) |
| Standard | $0.50 (text/image) | $3.00 | $60.00/1M |

### Nano Banana Pro — `gemini-3-pro-image`

| Tier | Input (per 1M tokens) | Output text (per 1M tokens) | Output images |
|---|---|---|---|
| Standard | $2.00 (text/image) | $12.00 | **$120.00/1M tokens** |

Per-image pricing on Standard tier:

| Resolution | Tokens per image | Cost per image |
|---|---|---|
| 1K (1024×1024) | 1120 | **$0.134** |
| 2K (2048×2048) | 1120 | **$0.134** |
| 4K (4096×4096) | 2000 | **$0.24** |

| Tier | Input (per 1M tokens) | Output text (per 1M tokens) | Output images |
|---|---|---|---|
| Batch | $1.00 (text/image) | $6.00 | **$0.067 @ 1K/2K** / **$0.12 @ 4K** |
| Flex | Same as Batch | Same as Batch | Same as Batch |
| Priority | $3.60 (text/image) | $21.60 | **$216.00/1M tokens** |

---

## 4. Cost Estimate: 5,000 Images at 1K Resolution

Rough estimate for generating **5,000 images** at **1024×1024 (1K)** resolution on the **Standard (pay-as-you-go) tier**:

| Model | Per-image cost | 5,000 images | Tiers available |
|---|---|---|---|
| **Nano Banana** (`gemini-2.5-flash-image`) | $0.039 | **~$195** | Std ($195), Batch ($97.50), Priority ($351) |
| **Nano Banana 2** (`gemini-3.1-flash-image`) | $0.067 | **~$335** | Std ($335), Batch ($170) |
| **Nano Banana Pro** (`gemini-3-pro-image`) | $0.134 | **~$670** | Std ($670), Batch ($335), Priority ($1,206) |

**Notes:**
- **Batch tier** cuts costs roughly in half (2× to 24-hour turnaround, no SLA)
- **Input tokens** are negligible for text-only prompts (~$0.25–$2.00 per 5K images depending on model)
- If prompts include reference images (for editing/consistency), input cost increases proportionally
- Google's **free tier** does NOT include Nano Banana models (paid tier required)
- Prices exclude any Google Cloud / Vertex AI markup if routed through enterprise accounts

---

## 5. Rate Limits

From [ai.google.dev/pricing](https://ai.google.dev/pricing) — Nano Banana models are available on the **paid tier only** (no free tier for image gen). Rate limits vary by tier:

| Tier | Requests per minute (RPM) | Requests per day (RPD) |
|---|---|---|
| Standard | Higher limits for production | — |
| Batch | No SLA, best-effort | — |

Higher rate limits available for production deployments via the **Pay-as-you-go** billing.

---

## 6. Authentication

1. Go to [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Click **Create API Key**
3. Copy the key and set it as an environment variable:

```bash
export GEMINI_API_KEY="your-api-key-here"
```

Or add it to `~/.goolge-img/config.yaml` (see CLI Usage section).

---

## 7. CLI Usage (GoolgeImageCreation)

### Basic usage

```bash
# Set your API key
export GEMINI_API_KEY="your-key-here"

# Generate with Nano Banana 2 (recommended)
goolge-img generate "A cyberpunk city at night with neon lights" -m gemini-3.1-flash-image

# Generate 4 images, 16:9, 2K resolution
goolge-img generate "Serene mountain lake" -n 4 -a 16:9 --resolution 2K -m gemini-3.1-flash-image

# Nano Banana v1 (cheaper, 1K max)
goolge-img generate "A cute cat" -m gemini-2.5-flash-image

# Nano Banana Pro (highest quality)
goolge-img generate "Photorealistic portrait" -m gemini-3-pro-image

# Output to a specific directory
goolge-img generate "Fantasy castle" -o ./my-images

# List models
goolge-img models

# See full help
goolge-img generate --help
```

### Config file

Create `~/.goolge-img/config.yaml`:

```yaml
# GoolgeImageCreation configuration
api_key: "your-gemini-api-key"
default_model: "gemini-3.1-flash-image"
default_count: 1
default_aspect_ratio: "1:1"
default_output_dir: "./goolge-images"
image_format: "png"
```

---

## 8. SDK Response Format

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

## 9. Limitations & Known Issues

- Image output is limited to **8 images per request**
- **Person generation** may be region-restricted
- The model may refuse certain prompts due to safety filters
- **Nano Banana v1** (`gemini-2.5-flash-image`) is capped at **1K (1024×1024)** resolution
- **Gemini Nano** (`gemini-nano-1`, `gemini-nano-2`) is a **separate on-device text-only** model — NOT related to Nano Banana. Do not confuse them.
- All Nano Banana models require a **paid tier** (no free tier for image generation)
- The `google-genai` SDK is newer than `google-generativeai` — some features may differ

---

## 10. Useful Links

- [Nano Banana Image Generation Guide](https://ai.google.dev/gemini-api/docs/image-generation)
- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Docs](https://ai.google.dev/gemini-api/docs)
- [Pricing](https://ai.google.dev/pricing)
- [Google Gen AI Python SDK](https://github.com/googleapis/python-genai)
- [Safety Settings](https://ai.google.dev/gemini-api/docs/safety-settings)
