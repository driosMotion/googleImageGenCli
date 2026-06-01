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
    type=click.Choice([
        "1:1", "1:4", "1:8", "2:3", "3:2", "3:4",
        "4:1", "4:3", "4:5", "5:4", "8:1", "9:16",
        "16:9", "21:9",
    ]),
    help="Aspect ratio of the generated image (Nano Banana 2 & Pro only).",
)
@click.option(
    "-r", "--resolution",
    default=None,
    type=click.Choice(["512", "1K", "2K", "4K"]),
    help="Image resolution. 512=512px (only Nano Banana 2), 1K=1024px, 2K=2048px, 4K=4096px.",
)
@click.option(
    "-o", "--output",
    default=None,
    help="Output directory (default: ./goolge-images/).",
)
@click.option(
    "-m", "--model",
    default="gemini-3.1-flash-image",
    help="Nano Banana model to use (gemini-2.5-flash-image, gemini-3.1-flash-image, gemini-3-pro-image).",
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
    resolution: str | None,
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
        console.print("  • gemini-2.5-flash-image  (Nano Banana v1 — image gen & editing, 1K max)")
        console.print("  • gemini-3.1-flash-image  (Nano Banana 2 — production, up to 4K, 14 ratios)")
        console.print("  • gemini-3-pro-image      (Nano Banana Pro — state-of-the-art, char consistency)")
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
                resolution=resolution,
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
    default="gemini-3.1-flash-image",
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
    console.print("[bold]Nano Banana — Image Generation Models[/bold]")
    console.print()
    console.print("[underline]Nano Banana (Gemini Flash Image) — image gen & editing:[/underline]")
    console.print("  gemini-2.5-flash-image   Nano Banana v1  — image gen & editing, 1K max res")
    console.print("  gemini-3.1-flash-image   Nano Banana 2   — production, 512px-4K, 14 ratios")
    console.print("  gemini-3-pro-image       Nano Banana Pro — state-of-the-art, char consistency")
    console.print()
    console.print("[underline]Pricing (Standard, 1K images):[/underline]")
    console.print("  gemini-2.5-flash-image   $0.039/image")
    console.print("  gemini-3.1-flash-image   $0.067/image")
    console.print("  gemini-3-pro-image       $0.134/image")
    console.print()
    console.print("[dim]See docs/ for full pricing, aspect ratios, and resolutions.[/dim]")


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


@main.command()
@click.argument(
    "csv_path",
    type=click.Path(exists=True, path_type=Path),
)
@click.option(
    "-o", "--output",
    default="goolge-batch",
    help="Output directory for all generated images.",
)
@click.option(
    "-n", "--count",
    default=1,
    type=click.IntRange(1, 8),
    help="Default number of images per prompt (overridden by CSV column).",
)
@click.option(
    "-a", "--aspect-ratio",
    default="1:1",
    type=click.Choice([
        "1:1", "1:4", "1:8", "2:3", "3:2", "3:4",
        "4:1", "4:3", "4:5", "5:4", "8:1", "9:16",
        "16:9", "21:9",
    ]),
    help="Default aspect ratio (overridden by CSV column).",
)
@click.option(
    "-r", "--resolution",
    default=None,
    type=click.Choice(["512", "1K", "2K", "4K"]),
    help="Default resolution (overridden by CSV column).",
)
@click.option(
    "-m", "--model",
    default="gemini-3.1-flash-image",
    help="Default Nano Banana model (overridden by CSV column).",
)
@click.option(
    "-k", "--api-key",
    default=None,
    help="Gemini API key (defaults to GEMINI_API_KEY env var).",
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
    "--dry-run",
    is_flag=True,
    help="Parse CSV and show what would be generated, without calling the API.",
)
def batch(
    csv_path: Path,
    output: str,
    count: int,
    aspect_ratio: str,
    resolution: str | None,
    model: str,
    api_key: str | None,
    image_format: str,
    person_generation: str,
    dry_run: bool,
):
    """Batch generate images from a CSV file.

    The CSV must have a 'prompt' column. Optional columns:
    count, aspect_ratio, resolution, model — these override the CLI defaults.

    Example CSV:
        prompt,count,aspect_ratio
        a cyberpunk cat,2,16:9
        a serene mountain lake,1,1:1
        fantasy castle interior,4,3:4
    """
    import csv

    if not dry_run:
        resolved_key = api_key or os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if not resolved_key:
            console.print("[red]Error:[/red] No API key found. Set GEMINI_API_KEY env var or pass --api-key.")
            raise click.Abort()

    # Read CSV
    rows: list[dict[str, str]] = []
    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or "prompt" not in reader.fieldnames:
            console.print("[red]Error:[/red] CSV must have a 'prompt' column.")
            console.print(f"Found columns: {reader.fieldnames}")
            raise click.Abort()
        for row in reader:
            prompt = row.get("prompt", "").strip()
            if prompt:
                rows.append(row)

    if not rows:
        console.print("[red]Error:[/red] No prompts found in CSV.")
        raise click.Abort()

    console.print(f"[bold]Loaded {len(rows)} prompt(s) from[/bold] [cyan]{csv_path}[/cyan]")

    if dry_run:
        console.print("\n[underline]Dry-run: would generate:[/underline]")
        for i, row in enumerate(rows, 1):
            c = int(row.get("count", count))
            ar = row.get("aspect_ratio", aspect_ratio)
            res = row.get("resolution", resolution or "default")
            m = row.get("model", model) or model
            console.print(f"  {i}. \"{row['prompt'][:60]}\"  — {c} img(s), {ar}, {res}, {m}")
        return

    # Resolve output dir
    output_dir = Path(output)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Build generator
    generator = GeminiImageGenerator(api_key=resolved_key, model=model)

    ext = "png" if image_format == "png" else "jpg"
    total_images = sum(int(row.get("count", count)) for row in rows)

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        overall = progress.add_task(
            f"Generating {total_images} image(s) across {len(rows)} prompt(s)...",
            total=total_images,
        )

        for row in rows:
            prompt = row["prompt"]
            c = int(row.get("count", count))
            ar = row.get("aspect_ratio", aspect_ratio)
            res = row.get("resolution", resolution)
            m = row.get("model", model) or model

            # Use per-row model if specified
            gen = generator
            if m != model:
                gen = GeminiImageGenerator(api_key=resolved_key, model=m)

            prompt_slug = slugify(prompt)[:40]

            try:
                images = gen.generate(
                    prompt=prompt,
                    count=c,
                    aspect_ratio=ar,
                    person_generation=person_generation,
                    resolution=res if res else None,
                )
            except Exception as e:
                console.print(f"\n[red]✗ Error on \"{prompt[:50]}\":[/red] {e}")
                progress.update(overall, advance=c)
                continue

            for i, img in enumerate(images, 1):
                filename = f"{prompt_slug}_{i}.{ext}"
                filepath = output_dir / filename
                img.save(filepath)
                progress.update(overall, advance=1)

    console.print(f"[green]Done![/green] {total_images} image(s) saved to [bold]{output_dir.resolve()}[/bold]")


if __name__ == "__main__":
    main()
