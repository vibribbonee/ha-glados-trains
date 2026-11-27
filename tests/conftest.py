"""Run the add-on next to a GLaDOS core checkout (GLADOS_CORE, default ../ha-glados)."""

from __future__ import annotations

import os
from pathlib import Path

import custom_components

CORE = Path(os.environ.get("GLADOS_CORE", Path(__file__).parents[2] / "ha-glados"))
custom_components.__path__.append(str(CORE / "custom_components"))

import pytest  # noqa: E402

from homeassistant.core import HomeAssistant  # noqa: E402
from homeassistant.helpers import area_registry as ar, device_registry as dr, entity_registry as er  # noqa: E402
from homeassistant.setup import async_setup_component  # noqa: E402
from homeassistant.util import dt as dt_util  # noqa: E402

from pytest_homeassistant_custom_component.common import MockConfigEntry  # noqa: E402

from datetime import datetime  # noqa: E402

NOW = datetime(2026, 11, 28, 7, 0, tzinfo=dt_util.get_time_zone("Europe/Amsterdam"))


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    return


@pytest.fixture
async def house(hass: HomeAssistant, freezer):
    """Nico at home in the bedroom with a Puck; GLaDOS set up."""
    await hass.config.async_set_time_zone("Europe/Amsterdam")
    freezer.move_to(NOW)
    bedroom = ar.async_get(hass).async_create("Bedroom").id
    source = MockConfigEntry(domain="test")
    source.add_to_hass(hass)
    devices = dr.async_get(hass)
    phone = devices.async_get_or_create(config_entry_id=source.entry_id, identifiers={("test", "phone")}).id
    ents = er.async_get(hass)
    for entity_id, device in (("device_tracker.phone", phone), ("notify.phone", phone),
                              ("assist_satellite.puck", None)):
        domain, obj = entity_id.split(".")
        ents.async_get_or_create(domain, "test", entity_id, suggested_object_id=obj, device_id=device)
    ents.async_update_entity("assist_satellite.puck", area_id=bedroom)
    hass.states.async_set("device_tracker.phone", "home")
    hass.states.async_set("notify.phone", "unknown")
    hass.states.async_set("assist_satellite.puck", "idle", {"supported_features": 3})
    hass.states.async_set("person.nico", "home", {"friendly_name": "nico",
                                                   "device_trackers": ["device_tracker.phone"]})
    assert await async_setup_component(hass, "homeassistant", {})
    core = MockConfigEntry(domain="glados", title="GLaDOS",
                           options={"chat_agent": "conversation.x",
                                    "announcer_voice": "tts.piper:announcer"})
    core.add_to_hass(hass)
    assert await hass.config_entries.async_setup(core.entry_id)
    await hass.async_block_till_done()
    return hass
