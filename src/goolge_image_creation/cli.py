"""CLI entry point for GoolgeImageCreation."""

import os
from pathlib import Path

import click
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

from goolge_image_creation import __version__
from goolge_image_creation.generator import GeminiImageGenerator

console = Console()

DEFAULT_CONFIG_PATH = Path.home() / ".goolge-img" / "config.yaml"


def load_config(config_path: Path) -> dict:
    """Load YAML config or return defaults."""
    import yaml

    if config_path.exists():
        with open(config_path) as f:
            return yaml.safe_load(f) or {}
    return {}


@click.group()
@click.version_option(version=__version__, prog_name="goolge-img")
def main():
    """GoolgeImageCreation — Generate images via the Google Gemini API."""


@main.command()
@click.argument("prompt", required=False)
@click.option(
    "-n", "--count",
    default=1,
    type=click.IntRange(1, 8),
    help="Number of images to generate (1–8).",
)
@click.option(
    "-a", "--aspect-ratio",
    default="1:1",
    type=click.Choice(["1:1", "3:4", "4:3", "9:16", "16:9"]),
    help="Aspect ratio of the generated image.",
)
@click.option(
    "-o", "--output",
    default=None,
    help="Output directory (default: ./goolge-images/).",
)
@click.option(
    "-m", "--model",
    default="gemini-2.0-flash-exp",
    help="Gemini model to use for generation.",
)
@click.option(
    "-k", "--api-key",
    default=None,
    help="Gemini API key (defaults to GEMINI_API_KEY env var).",
)
@click.option(
    "--config",
    "config_path",
    default=None,
    type=click.Path(exists=True, path_type=Path),
    help="Path to YAML config file.",
)
@click.option(
    "--format",
    "image_format",
    default="png",
    type=click.Choice(["png", "jpeg"]),
    help="Output image format.",
)
@click.option(
    "--person-generation",
    default="allow",
    type=click.Choice(["allow", "dont_allow"]),
    help="Whether to allow person generation.",
)
@click.option(
    "--list-models",
    is_flag=True,
    help="List available models and exit.",
)
def generate(
    prompt: str,
    count: int,
    aspect_ratio: str,
    output: str | None,
    model: str,
    api_key: str | None,
    config_path: Path | None,
    image_format: str,
    person_generation: str,
    list_models: bool,
):
    """Generate images from a text PROMPT using Google Gemini API.

    Example:

        goolge-img generate "A cat riding a bicycle through a neon city"
    """
    if list_models:
        console.print("[bold]Available models for image generation:[/bold]")
        console.print("  • gemini-2.0-flash-exp    (experimental — native image gen)")
        console.print("  • gemini-2.0-flash-001    (stable, may support image gen)")
        console.print("  • gemini-2.5-flash-image  (Nano Banana v1 — image gen & editing)")
        console.print("  • gemini-3.1-flash-image  (Nano Banana 2 — high-volume image gen)")
        console.print("  • gemini-3-pro-image      (Nano Banana Pro — state-of-the-art)")
        console.print()
        console.print("[dim]Run `goolge-img models` for full model listing.[/dim]")
        return

    if not prompt:
        console.print("[red]Error:[/red] PROMPT argument is required for image generation.")
        console.print("Use [bold]--list-models[/bold] to list available models, or provide a prompt:")
        console.print("  goolge-img generate \"a cyberpunk cat\"")
        raise click.Abort()

    # Resolve API key
    resolved_key = api_key or os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not resolved_key:
        # Try config
        cfg = {}
        if config_path:
            cfg = load_config(config_path)
        resolved_key = cfg.get("api_key") or cfg.get("gemini_api_key")
        if not resolved_key:
            console.print("[red]Error:[/red] No API key found. Set GEMINI_API_KEY env var, pass --api-key, or add to config.")
            raise click.Abort()

    # Resolve output directory
    output_dir = Path(output or "goolge-images")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Generate
    generator = GeminiImageGenerator(api_key=resolved_key, model=model)

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        task = progress.add_task(f"Generating {count} image(s)...", total=count)

        try:
            images = generator.generate(
                prompt=prompt,
                count=count,
                aspect_ratio=aspect_ratio,
                person_generation=person_generation,
            )
        except Exception as e:
            progress.stop()
            console.print(f"[red]Error during generation:[/red] {e}")
            raise click.Abort()

        for i, image_data in enumerate(images, 1):
            ext = "png" if image_format == "png" else "jpg"
            filename = f"{slugify(prompt)[:40]}_{i}.{ext}"
            filepath = output_dir / filename
            image_data.save(filepath)
            progress.update(task, advance=1)

    console.print(f"[green]Done![/green] {len(images)} image(s) saved to [bold]{output_dir.resolve()}[/bold]")


@main.command()
@click.option(
    "-k", "--api-key",
    default=None,
    help="Gemini API key (defaults to GEMINI_API_KEY env var).",
)
@click.option(
    "-m", "--model",
    default="gemini-2.0-flash-exp",
    help="Model name to query.",
)
@click.option(
    "--list-all",
    is_flag=True,
    help="Fetch real-time model list from the API (requires API key).",
)
def models(api_key: str | None, model: str, list_all: bool):
    """List available models and their capabilities."""
    if list_all:
        resolved_key = api_key or os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if not resolved_key:
            console.print("[red]Error:[/red] API key required to list models from the API.")
            raise click.Abort()

        generator = GeminiImageGenerator(api_key=resolved_key, model=model)
        try:
            available = generator.list_models()
            console.print(f"[bold]Models available via API:[/bold]")
            for m in available:
                console.print(f"  • {m}")
        except Exception as e:
            console.print(f"[red]Error fetching models:[/red] {e}")
        return

    # Static reference
    console.print("[bold]Google Gemini Models — Image Generation[/bold]")
    console.print()
    console.print("[underline]Gemini native image generation:[/underline]")
    console.print("  gemini-2.0-flash-exp     Experimental, supports native image gen")
    console.print("  gemini-2.0-flash-001     Stable release, may include image gen")
    console.print()
    console.print("[underline]Nano Banana (Gemini Flash Image) — image gen & editing:[/underline]")
    console.print("  gemini-2.5-flash-image   Nano Banana v1 — image generation & editing")
    console.print("  gemini-3.1-flash-image   Nano Banana 2 — faster, high-volume image gen")
    console.print("  gemini-3-pro-image       Nano Banana Pro — state-of-the-art image gen")
    console.print()
    console.print("[underline]Other Gemini models (text-only):[/underline]")
    console.print("  gemini-2.0-flash-lite    Faster, lower cost, text-only")
    console.print("  gemini-2.5-flash        Latest reasoning-capable Flash")
    console.print("  gemini-2.5-pro          Max reasoning & multimodal")
    console.print()
    console.print("[underline]Imagen models (via Vertex AI / dedicated API):[/underline]")
    console.print("  imagen-3.0-generate-001  High-quality text-to-image (Vertex)")
    console.print("  imagen-3.0-fast-001      Faster, lower-cost variant")
    console.print()
    console.print("[dim]See docs/ for full parameter reference and pricing.[/dim]")


@main.command()
@click.option(
    "-o", "--output",
    default="goolge-images",
    help="Output directory for the example image.",
)
@click.option(
    "-k", "--api-key",
    default=None,
)
def demo(output: str, api_key: str | None):
    """Run a quick demo with a sample prompt."""
    prompt = "A serene mountain lake at sunset, digital art style"
    ctx = click.get_current_context()
    ctx.invoke(generate, prompt=prompt, count=1, output=output, api_key=api_key)


def slugify(text: str) -> str:
    """Turn text into a filesystem-safe string."""
    import re
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    text = re.sub(r"\s+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


if __name__ == "__main__":
    main()
