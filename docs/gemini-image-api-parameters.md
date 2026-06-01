# Gemini Nano Banana — Complete API Parameters Reference

> **Project:** GoolgeImageCreation
> **Last updated:** 2026-06-01
> **SDK:** google-genai v2.7.0+
> **Source:** [ai.google.dev/gemini-api/docs/image-generation](https://ai.google.dev/gemini-api/docs/image-generation)

---

## 1. GenerateContentConfig (Top-level)

All image generation goes through `GenerateContentConfig`. These are the fields accepted by the SDK's `types.GenerateContentConfig`.

| Parameter | Type | Description | Compatible models | Notes |
|---|---|---|---|---|
| `response_modalities` | `list[str]` | `["TEXT", "IMAGE"]` — required for image output | All | Without this, the model returns text only |
| `system_instruction` | `str` | System prompt to guide output | All | |
| `temperature` | `float` | Randomness control (0.0–2.0, default ~1.0) | All | |
| `top_p` | `float` | Nucleus sampling (0.0–1.0) | All | |
| `top_k` | `int` | Top-k sampling | All | |
| `candidate_count` | `int` | Number of response candidates (1–8) | All | For images, typically handled via loop |
| `max_output_tokens` | `int` | Maximum output tokens | All | |
| `stop_sequences` | `list[str]` | Sequences that stop generation | All | |
| `seed` | `int` | Seed for reproducibility | All | |
| `response_mime_type` | `str` | `"text/plain"`, `"application/json"` | All | For structured output |
| `response_schema` | `dict` | JSON schema for output | All | Requires `response_mime_type: "application/json"` |
| `response_json_schema` | `dict` | Alternative JSON schema field | All | |
| `safety_settings` | `list[SafetySetting]` | Safety thresholds per category | All | See Safety Settings section |
| `tools` | `list[Tool]` | Tools (Google Search grounding, etc.) | Nano Banana 2 & Pro | |
| `tool_config` | `ToolConfig` | Tool configuration | Nano Banana 2 & Pro | |
| `routing_config` | `RoutingConfig` | Model routing config | All | |
| `model_selection_config` | `ModelSelectionConfig` | Model selection config | All | |
| `labels` | `dict[str, str]` | Labels for tracking/auditing | All | |
| `cached_content` | `str` | Use cached content | All | |
| `media_resolution` | `str` | Input media resolution | All | |
| `speech_config` | `SpeechConfig` | Speech configuration | All | |
| `audio_timestamp` | `bool` | Audio timestamps | All | |
| `thinking_config` | `ThinkingConfig` | Thinking/reasoning config | All | |
| `image_config` | `ImageConfig` | **Image-specific parameters** | All | **This is the key field** — see ImageConfig section |
| `enable_enhanced_civic_answers` | `bool` | Enhanced civic answers | All | |
| `model_armor_config` | `ModelArmorConfig` | Model Armor configuration | All | |
| `automatic_function_calling` | `AutomaticFunctionCallingConfig` | Auto function calling | All | |
| `service_tier` | `str` | `"standard"`, `"batch"`, `"flex"`, `"priority"` | All | Controls cost / latency tradeoff |
| `http_options` | `HttpOptions` | HTTP request options | All | Internal SDK use |
| `should_return_http_response` | `bool` | Return raw HTTP response | All | Internal SDK use |
| `response_logprobs` | `bool` | Return log probabilities | All | |
| `logprobs` | `int` | Number of logprobs to return | All | |
| `presence_penalty` | `float` | Presence penalty (-2.0 to 2.0) | All | |
| `frequency_penalty` | `float` | Frequency penalty (-2.0 to 2.0) | All | |
| `audio_timestamp` | `bool` | Include audio timestamps | All | |

---

## 2. ImageConfig (Sub-config)

This is the dedicated configuration block for image generation. Pass it as `image_config=types.ImageConfig(...)` inside `GenerateContentConfig`.

| Parameter | Type | Possible values | Compatible models | Enterprise only? |
|---|---|---|---|---|
| `aspect_ratio` | `Optional[str]` | See aspect ratio table below | Nano Banana 2 & Pro | No |
| `image_size` | `Optional[str]` | `"512"`, `"1K"`, `"2K"`, `"4K"` | See resolution matrix | No |
| `person_generation` | `Optional[str]` | `"allow"`, `"dont_allow"` | All | **Yes** — Developer API rejects this |
| `prominent_people` | `Optional[ProminentPeople]` | `ProminentPeople` enum (check SDK for values) | Pro? | Likely |
| `output_mime_type` | `Optional[str]` | `"image/png"`, `"image/jpeg"` | All | No |
| `output_compression_quality` | `Optional[int]` | 1–100 (JPEG quality) | All | Only applies with `image/jpeg` |
| `image_output_options` | `Optional[ImageConfigImageOutputOptions]` | Sub-config (check SDK for fields) | ? | ? |

### Python SDK usage

```python
from google.genai import types

config = types.GenerateContentConfig(
    response_modalities=["TEXT", "IMAGE"],
    image_config=types.ImageConfig(
        aspect_ratio="16:9",
        image_size="2K",
        person_generation="allow",          # Enterprise only!
        output_mime_type="image/jpeg",
        output_compression_quality=85,
    ),
)
```

### ⚠️ person_generation caveat

The `person_generation` field is **only supported in Gemini Enterprise Agent Platform mode** (Vertex AI). The Developer API (ai.google.dev) rejects it with:

```
person_generation parameter is only supported in Gemini Enterprise Agent Platform mode, not in Gemini Developer API mode.
```

**Safe pattern:** only include it when explicitly set to a non-default value:

```python
img_kwargs = {}
if aspect_ratio:
    img_kwargs["aspect_ratio"] = aspect_ratio
if resolution:
    img_kwargs["image_size"] = resolution
if person_generation != "allow":  # Only pass if explicitly non-default
    img_kwargs["person_generation"] = person_generation
if output_mime_type:
    img_kwargs["output_mime_type"] = output_mime_type
if compression_quality:
    img_kwargs["output_compression_quality"] = compression_quality
if img_kwargs:
    config_kwargs["image_config"] = types.ImageConfig(**img_kwargs)
```

---

## 3. Resolution Matrix

| `image_size` value | Pixel dimensions | Nano Banana v1 (`2.5-flash-image`) | Nano Banana 2 (`3.1-flash-image`) | Nano Banana Pro (`3-pro-image`) |
|---|---|---|---|---|
| `"512"` (0.5K) | 512×512 | ❌ | ✅ ($0.045/img) | ❌ |
| `"1K"` | 1024×1024 | ✅ ($0.039/img, **max**) | ✅ ($0.067/img) | ✅ ($0.134/img) |
| `"2K"` | 2048×2048 | ❌ | ✅ ($0.101/img) | ✅ ($0.134/img) |
| `"4K"` | 4096×4096 | ❌ | ✅ ($0.151/img) | ✅ ($0.24/img) |

### Token consumption per resolution

| Resolution | Tokens per image |
|---|---|
| 512px (0.5K) | 747 |
| 1024px (1K) | 1120 (1290 for gemini-2.5-flash-image) |
| 2048px (2K) | 1680 |
| 4096px (4K) | 2520 (2000 for gemini-3-pro-image) |

---

## 4. Aspect Ratios

| Ratio | Nano Banana v1 | Nano Banana 2 & Pro | Common use case |
|---|---|---|---|
| `1:1` | ✅ (only) | ✅ | Square — icons, thumbnails, social |
| `1:4` | ❌ | ✅ | Vertical banner / phone wallpaper |
| `1:8` | ❌ | ✅ | Extreme vertical (story, scroll) |
| `2:3` | ❌ | ✅ | Portrait photo |
| `3:2` | ❌ | ✅ | Classic photo print |
| `3:4` | ❌ | ✅ | Portrait / print |
| `4:1` | ❌ | ✅ | Wide banner / panorama |
| `4:3` | ❌ | ✅ | Classic screen / print |
| `4:5` | ❌ | ✅ | Social portrait (Instagram) |
| `5:4` | ❌ | ✅ | Print / photo |
| `8:1` | ❌ | ✅ | Extreme wide banner |
| `9:16` | ❌ | ✅ | Vertical video / TikTok / Reels |
| `16:9` | ❌ | ✅ | Widescreen / YouTube / monitor |
| `21:9` | ❌ | ✅ | Ultrawide / cinema |

---

## 5. Safety Settings

Each category accepts one of four threshold levels:

| Threshold | Behavior |
|---|---|
| `BLOCK_NONE` | Allow everything (not recommended) |
| `BLOCK_ONLY_HIGH` | Block only high-confidence harmful content |
| `BLOCK_MEDIUM_AND_ABOVE` | Block medium and high (default) |
| `BLOCK_LOW_AND_ABOVE` | Most restrictive, block anything suspicious |

```python
from google.genai import types

safety_settings = [
    types.SafetySetting(
        category="HARM_CATEGORY_HARASSMENT",
        threshold="BLOCK_MEDIUM_AND_ABOVE",
    ),
    types.SafetySetting(
        category="HARM_CATEGORY_HATE_SPEECH",
        threshold="BLOCK_MEDIUM_AND_ABOVE",
    ),
    types.SafetySetting(
        category="HARM_CATEGORY_SEXUALLY_EXPLICIT",
        threshold="BLOCK_MEDIUM_AND_ABOVE",
    ),
    types.SafetySetting(
        category="HARM_CATEGORY_DANGEROUS_CONTENT",
        threshold="BLOCK_MEDIUM_AND_ABOVE",
    ),
]
```

### Safety categories

| Category | Description |
|---|---|
| `HARM_CATEGORY_HARASSMENT` | Harassing or bullying content |
| `HARM_CATEGORY_HATE_SPEECH` | Hate speech / discriminatory content |
| `HARM_CATEGORY_SEXUALLY_EXPLICIT` | Sexually explicit content |
| `HARM_CATEGORY_DANGEROUS_CONTENT` | Dangerous / violent content |
| `HARM_CATEGORY_CIVIC_INTEGRITY` | Civic integrity / election-related |
| `HARM_CATEGORY_CIVIC` | Civic-related harms |

---

## 6. Service Tiers (Cost Control)

Pass via `GenerateContentConfig(service_tier="...")`:

| Tier | Cost vs Standard | Latency | When to use |
|---|---|---|---|
| `"standard"` | 100% (base price) | Real-time | Default; production |
| `"batch"` | ~50% | 2–24h (no SLA) | Bulk generation, no rush |
| `"flex"` | ~50% | 2–24h (no SLA) | Same as Batch |
| `"priority"` | ~180% | Prioritized | Urgent generation |

---

## 7. Models Overview

| API Model ID | Codename | Cost (1K img) | Max resolution | Best for |
|---|---|---|---|---|
| `gemini-2.5-flash-image` | Nano Banana v1 | $0.039 | 1K (1024×1024) | Budget / bulk / thumbnails |
| `gemini-3.1-flash-image` | Nano Banana 2 | $0.067 | 4K (4096×4096) | **Recommended** — best value |
| `gemini-3-pro-image` | Nano Banana Pro | $0.134 | 4K (4096×4096) | Maximum quality / character consistency |

### Capabilities by model

| Capability | Nano Banana v1 | Nano Banana 2 | Nano Banana Pro |
|---|---|---|---|
| Text-to-image | ✅ | ✅ | ✅ |
| Image editing (text + image) | ✅ | ✅ | ✅ |
| Multi-turn editing (chat) | ✅ | ✅ | ✅ |
| Multiple aspect ratios (14) | ❌ (1:1 only) | ✅ | ✅ |
| Google Search grounding | ❌ | ✅ | ✅ |
| Google Maps grounding | ❌ | ✅ | ✅ |
| Character consistency | ❌ | ❌ | ✅ |
| Object inclusion | ❌ | ❌ | ✅ |
| 512px (0.5K) ultra-cheap | ❌ | ✅ | ❌ |

---

## 8. SDK Response Structure

```python
GenerateContentResponse
├── candidates[0]
│   ├── content
│   │   ├── parts[]
│   │   │   ├── Part(text="Generated caption")      # TEXT modality
│   │   │   └── Part(inline_data=Blob(
│   │   │       mime_type="image/png",
│   │   │       data=bytes
│   │   │   ))                                       # IMAGE modality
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

## 9. GoolgeImageCreation CLI Flag Mapping

| CLI flag | API parameter | Default | Notes |
|---|---|---|---|
| `-m, --model` | `model` | `gemini-3.1-flash-image` | Model ID string |
| `-n, --count` | `candidate_count` / loop | 1 | 1–8 images |
| `-a, --aspect-ratio` | `image_config.aspect_ratio` | `"1:1"` | 14 ratios |
| `-r, --resolution` | `image_config.image_size` | None (model default) | `"512"`, `"1K"`, `"2K"`, `"4K"` |
| `--format` | `image_config.output_mime_type` | `"png"` | `"png"` or `"jpeg"` |
| `--person-generation` | `image_config.person_generation` | `"allow"` | Enterprise only — ignored unless non-default |
| `-k, --api-key` | `api_key` | env `GEMINI_API_KEY` | Override |
| `-o, --output` | (output directory) | `./goolge-images/` | Not an API param |
| `-m, --model` | `model` | default | Model selection |
| `--list-models` | (info) | — | Lists models and exits |

### CLI flags NOT yet exposed (potential additions)

| API parameter | CLI idea | Why |
|---|---|---|
| `service_tier` | `--tier standard\|batch\|flex\|priority` | Cost control |
| `safety_settings` | `--safety-block-medium` etc. | Content filtering |
| `seed` | `--seed 42` | Reproducibility |
| `output_compression_quality` | `--quality 85` | JPEG quality |
| `temperature` | `--temperature 0.8` | Creativity control |

---

## 10. Common Errors

| Error | Cause | Fix |
|---|---|---|
| `"GenerateContentConfig" object has no field "response_format"` | Using `response_format` instead of `image_config` | Use `image_config=types.ImageConfig(...)` |
| `1 validation error for GenerateContentConfig / response_format / Extra inputs are not permitted` | Passing `response_format` to constructor | Use `image_config` |
| `person_generation parameter is only supported in Gemini Enterprise Agent Platform mode` | Setting `person_generation` on Developer API | Omit the field or set to `"allow"` only in Enterprise |
| `API key not valid` | Invalid/expired API key | Generate new key at aistudio.google.com |
| `400 INVALID_ARGUMENT` | Bad request params | Check model ID, aspect ratio, resolution values |
| `429 RESOURCE_EXHAUSTED` | Credits depleted | Top up billing at ai.studio/projects |
| Free-tier errors | No free tier for Nano Banana | Upgrade to paid tier |

---

## 11. Useful Links

- [Nano Banana Image Generation Guide](https://ai.google.dev/gemini-api/docs/image-generation)
- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Docs](https://ai.google.dev/gemini-api/docs)
- [Pricing](https://ai.google.dev/pricing)
- [Google Gen AI Python SDK](https://github.com/googleapis/python-genai)
- [Safety Settings](https://ai.google.dev/gemini-api/docs/safety-settings)
