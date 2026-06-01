"""Image generator — wraps the Google Gemini API for image generation."""

import io
import base64
from typing import Sequence

from PIL import Image

try:
    from google import genai
    from google.genai import types as genai_types
    HAS_GENAI = True
except ImportError:
    HAS_GENAI = False


class GeminiImageGenerator:
    """Generate images using the Google Gemini API (Nano Banana models)."""

    # Nano Banana 2 & Pro support all 14 aspect ratios
    ASPECT_RATIOS = [
        "1:1", "1:4", "1:8", "2:3", "3:2", "3:4",
        "4:1", "4:3", "4:5", "5:4", "8:1", "9:16",
        "16:9", "21:9",
    ]

    # Supported resolutions
    RESOLUTIONS = ["512", "1K", "2K", "4K"]

    def __init__(self, api_key: str, model: str = "gemini-3.1-flash-image"):
        if not HAS_GENAI:
            raise ImportError(
                "The 'google-genai' package is required. Install it with:\n"
                "  pip install google-genai"
            )
        self.api_key = api_key
        self.model = model
        self.client = genai.Client(api_key=api_key)

    def generate(
        self,
        prompt: str,
        count: int = 1,
        aspect_ratio: str = "1:1",
        person_generation: str = "allow",
        resolution: str | None = None,
    ) -> list[Image.Image]:
        """Generate images from a text prompt.

        Args:
            prompt: Text description of the image to generate.
            count: Number of images to generate (1–8).
            aspect_ratio: Aspect ratio — one of ASPECT_RATIOS.
            person_generation: Whether to allow people in generated images.
            resolution: Image resolution — "512", "1K", "2K", or "4K".
                        Pass None for model default.

        Returns:
            List of PIL Image objects.
        """
        # Build the generation config
        config_kwargs: dict = {
            "response_modalities": ["TEXT", "IMAGE"],
        }

        # Add aspect ratio, resolution via ImageConfig
        img_config_kwargs: dict[str, str] = {}
        if aspect_ratio:
            img_config_kwargs["aspect_ratio"] = aspect_ratio
        if resolution:
            img_config_kwargs["image_size"] = resolution
        # Only pass person_generation if explicitly set to non-default
        # (Developer API rejects this parameter — only Enterprise supports it)
        if person_generation != "allow":
            img_config_kwargs["person_generation"] = person_generation
        if img_config_kwargs:
            config_kwargs["image_config"] = genai_types.ImageConfig(**img_config_kwargs)

        generation_config = genai_types.GenerateContentConfig(**config_kwargs)

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=generation_config,
        )

        images: list[Image.Image] = []
        for part in response.candidates[0].content.parts:
            if part.inline_data and part.inline_data.mime_type.startswith("image/"):
                image_data = part.inline_data.data
                if isinstance(image_data, bytes):
                    img = Image.open(io.BytesIO(image_data))
                    images.append(img)
                    if len(images) >= count:
                        break
                else:
                    # Base64-encoded
                    img = Image.open(io.BytesIO(base64.b64decode(image_data)))
                    images.append(img)
                    if len(images) >= count:
                        break

        if not images:
            # Fallback: try to read the response as text and look for images
            text = response.text
            raise RuntimeError(
                f"No images returned by the model. Response text: {text[:500]}"
            )

        return images

    def list_models(self) -> list[str]:
        """Fetch available models from the Gemini API."""
        models = self.client.models.list()
        return [m.name for m in models]
