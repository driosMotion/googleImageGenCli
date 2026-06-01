"""Tests for GoolgeImageCreation."""

from pathlib import Path
from goolge_image_creation import __version__


def test_version():
    assert __version__ == "0.1.0"


def test_cli_help():
    """Verify the CLI entry point works (help text)."""
    from click.testing import CliRunner
    from goolge_image_creation.cli import main

    runner = CliRunner()
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0
    assert "Generate images via the Google Gemini API" in result.output


def test_generate_help():
    """Verify the generate subcommand help."""
    from click.testing import CliRunner
    from goolge_image_creation.cli import main

    runner = CliRunner()
    result = runner.invoke(main, ["generate", "--help"])
    assert result.exit_code == 0
    assert "Generate images from a text PROMPT" in result.output


def test_models_command():
    """Verify the models subcommand."""
    from click.testing import CliRunner
    from goolge_image_creation.cli import main

    runner = CliRunner()
    result = runner.invoke(main, ["models"])
    assert result.exit_code == 0
    assert "Nano Banana" in result.output
    assert "gemini-3.1-flash-image" in result.output


def test_generator_import():
    """Verify the generator module can be imported."""
    from goolge_image_creation.generator import GeminiImageGenerator
    assert GeminiImageGenerator.__name__ == "GeminiImageGenerator"


def test_slugify():
    """Test the slugify utility function."""
    from goolge_image_creation.cli import slugify

    assert slugify("Hello World!") == "hello-world"
    assert slugify("A cat & dog") == "a-cat-dog"
    assert slugify("  Spaces   ") == "spaces"
