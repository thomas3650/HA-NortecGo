"""Tests that the integration uses no deprecated Home Assistant APIs."""

import json
import logging
from pathlib import Path
import subprocess
import sys
from unittest.mock import AsyncMock

from homeassistant.core import HomeAssistant
from pynortecgo import Vehicle
import pytest
from pytest_homeassistant.common import MockConfigEntry

from .conftest import FAKE_VEHICLE_NAME, make_vehicle, setup_integration

ROOT = Path(__file__).parent.parent

_IMPORT_CHECK_SCRIPT = """
import importlib
import json
import logging
import pkgutil

warnings: list[dict[str, str]] = []


class _Capture(logging.Handler):
    def emit(self, record: logging.LogRecord) -> None:
        if record.name.startswith("homeassistant") and record.levelno >= logging.WARNING:
            warnings.append(
                {
                    "logger": record.name,
                    "level": record.levelname,
                    "message": record.getMessage(),
                }
            )


logging.getLogger("homeassistant").addHandler(_Capture())
pkg = importlib.import_module("custom_components.nortec_go")
for module_info in pkgutil.walk_packages(pkg.__path__, prefix=f"{pkg.__name__}."):
    importlib.import_module(module_info.name)

print(json.dumps(warnings))
"""


def test_no_import_deprecations() -> None:
    """Importing every integration module emits no Home Assistant deprecation warnings."""
    result = subprocess.run(
        [sys.executable, "-c", _IMPORT_CHECK_SCRIPT],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    assert json.loads(result.stdout) == []


@pytest.mark.parametrize(
    ("initial_vehicle", "updated_vehicle"),
    [
        (
            make_vehicle(name=FAKE_VEHICLE_NAME, brand="Example", model="Model E"),
            make_vehicle(name="", brand=None, model=None),
        ),
        (
            make_vehicle(name="", brand=None, model=None),
            make_vehicle(name="Other car", brand="Other", model="Model X"),
        ),
    ],
    ids=["named_car_then_unnamed", "unnamed_car_then_named"],
)
async def test_no_runtime_deprecations_for_car_device(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    mock_client: AsyncMock,
    caplog: pytest.LogCaptureFixture,
    initial_vehicle: Vehicle,
    updated_vehicle: Vehicle,
) -> None:
    """Setting up and updating the car device emits no Home Assistant deprecation warnings."""
    mock_client.get_vehicle.return_value = initial_vehicle
    with caplog.at_level(logging.WARNING):
        await setup_integration(hass, mock_config_entry)
        mock_client.get_vehicle.return_value = updated_vehicle
        await mock_config_entry.runtime_data.async_read_now(with_car=True)
        await hass.async_block_till_done()

    warnings = [
        (record.name, record.getMessage())
        for record in caplog.records
        if record.levelno >= logging.WARNING
        and record.name
        in {"homeassistant.helpers.frame", "homeassistant.helpers.device_registry"}
    ]
    assert warnings == []
