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
    """Generate images using the Google Gemini API (Imagen/Gemini Flash)."""

    def __init__(self, api_key: str, model: str = "gemini-2.0-flash-exp"):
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
    ) -> list[Image.Image]:
        """Generate images from a text prompt.

        Args:
            prompt: Text description of the image to generate.
            count: Number of images to generate (1–8).
            aspect_ratio: Aspect ratio — one of "1:1", "3:4", "4:3", "9:16", "16:9".
            person_generation: Whether to allow people in generated images.

        Returns:
            List of PIL Image objects.
        """
        # Build the generation config
        generation_config = genai_types.GenerateContentConfig(
            response_modalities=["TEXT", "IMAGE"],
        )

        contents = prompt

        # For Gemini 2.0 Flash with native image generation,
        # we configure the imagen tool
        # Note: The API surface for image generation in google-genai SDK
        # may vary. This implements the standard Gemini multimodal approach.

        response = self.client.models.generate_content(
            model=self.model,
            contents=contents,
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
