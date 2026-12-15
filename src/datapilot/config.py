"""Central application settings.

Keep secrets out of source control. Future connector credentials should be
provided through environment variables or a deployment secrets manager.
"""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "DataPilot"
    environment: str = os.getenv("DATAPILOT_ENV", "development")
    log_level: str = os.getenv("DATAPILOT_LOG_LEVEL", "INFO").upper()


settings = Settings()
