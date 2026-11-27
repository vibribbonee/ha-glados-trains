"""Pick the train sensors and the walk to the station."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.config_entries import ConfigEntry, ConfigFlow, ConfigFlowResult, OptionsFlow
from homeassistant.core import callback
from homeassistant.helpers import selector

from .const import CONF_HEADS_UP, CONF_SENSORS, CONF_WALK, DEFAULTS, DOMAIN


def _minutes(low: int, high: int) -> selector.NumberSelector:
    return selector.NumberSelector(selector.NumberSelectorConfig(
        min=low, max=high, step=1, unit_of_measurement="min",
        mode=selector.NumberSelectorMode.BOX))


def _schema(current: dict[str, Any]) -> vol.Schema:
    return vol.Schema({
        vol.Required(CONF_SENSORS, default=list(current[CONF_SENSORS])): selector.EntitySelector(
            selector.EntitySelectorConfig(domain="sensor", device_class="timestamp", multiple=True)
        ),
        vol.Required(CONF_WALK, default=int(current[CONF_WALK])): _minutes(0, 120),
        vol.Required(CONF_HEADS_UP, default=int(current[CONF_HEADS_UP])): _minutes(0, 120),
    })


def _clean(user_input: dict[str, Any]) -> dict[str, Any]:
    return {**user_input, CONF_WALK: int(user_input[CONF_WALK]),
            CONF_HEADS_UP: int(user_input[CONF_HEADS_UP])}


class TrainsConfigFlow(ConfigFlow, domain=DOMAIN):
    """Add trains to GLaDOS."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")
        if not self.hass.config_entries.async_entries("glados"):
            return self.async_abort(reason="glados_missing")
        if user_input is not None:
            return self.async_create_entry(title="GLaDOS trains", data={}, options=_clean(user_input))
        return self.async_show_form(step_id="user", data_schema=_schema(DEFAULTS))

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> OptionsFlow:
        return TrainsOptionsFlow()


class TrainsOptionsFlow(OptionsFlow):
    """Change the sensors and the walk."""

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        if user_input is not None:
            return self.async_create_entry(data=_clean(user_input))
        return self.async_show_form(
            step_id="init", data_schema=_schema({**DEFAULTS, **self.config_entry.options}))
