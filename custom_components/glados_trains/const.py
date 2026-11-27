"""Constants for GLaDOS trains."""

DOMAIN = "glados_trains"

CONF_SENSORS = "departure_sensors"  # timestamp sensors, one per train or route
CONF_WALK = "walk_minutes"  # from home to the station
CONF_HEADS_UP = "heads_up_minutes"  # before leaving home; 0: none

DEFAULTS: dict = {CONF_SENSORS: [], CONF_WALK: 15, CONF_HEADS_UP: 30}
