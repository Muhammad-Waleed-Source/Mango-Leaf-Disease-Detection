"""Entry point for the Mango Leaf Disease Detection Gradio web application."""

from __future__ import annotations

import argparse
import os

from src.config import ASSETS_DIR
from src.ui.app_layout import build_app
from src.ui.styles import CUSTOM_CSS, create_theme


def parse_args() -> argparse.Namespace:
    """Parse optional CLI server arguments."""
    parser = argparse.ArgumentParser(description="Launch the Mango Leaf Disease Detection Gradio app.")
    parser.add_argument(
        "--host",
        default=os.getenv("GRADIO_SERVER_NAME", "127.0.0.1"),
        help="Server bind address (default: 127.0.0.1).",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=int(os.getenv("GRADIO_SERVER_PORT", "7860")),
        help="Server port (default: 7860).",
    )
    parser.add_argument(
        "--share",
        action="store_true",
        default=os.getenv("GRADIO_SHARE", "").lower() in {"1", "true", "yes"},
        help="Enable a temporary public Gradio share link.",
    )
    return parser.parse_args()


def main() -> None:
    """Build and launch the Gradio application."""
    args = parse_args()
    demo = build_app()
    demo.launch(
        server_name=args.host,
        server_port=args.port,
        share=args.share,
        theme=create_theme(),
        css=CUSTOM_CSS,
        allowed_paths=[str(ASSETS_DIR)],
        show_error=True,
    )


if __name__ == "__main__":
    main()
