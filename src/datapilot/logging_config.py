"""Consistent application logging configuration."""

import logging

from datapilot.config import settings


def configure_logging() -> None:
    """Configure basic console logging once at application startup."""
    logging.basicConfig(
        level=getattr(logging, settings.log_level, logging.INFO),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
