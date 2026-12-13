from datapilot import __version__
from datapilot.config import settings


def test_application_version_is_defined():
    assert __version__ == "0.1.0"


def test_default_environment_is_not_empty():
    assert settings.environment
