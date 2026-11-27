"""GLaDOS trains: an add-on that tells you which train to catch, and when to leave.

Registers with GLaDOS through her add-on interface: two tools (next_train,
set_train_reminder), a line in her instructions, and a job that says the
heads-up and "leave now". Remove the add-on and they are gone.
"""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from custom_components.glados.addon import Addon, async_register_addon

from .const import DOMAIN
from .trains import PROMPT, TrainWatch, addon_tools


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Register the train tools and the reminder job with GLaDOS."""
    watch = TrainWatch(hass, entry)
    entry.async_on_unload(
        async_register_addon(
            hass,
            Addon(domain=DOMAIN, name="Trains", tools=addon_tools(entry),
                  prompt=lambda hass: PROMPT, start=watch.start),
        )
    )
    entry.async_on_unload(entry.add_update_listener(_reload))
    return True


async def _reload(hass: HomeAssistant, entry: ConfigEntry) -> None:
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Nothing to unload beyond what async_on_unload removes."""
    return True
