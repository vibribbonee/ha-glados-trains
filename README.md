# GLaDOS trains

> **Replaced.** Since GLaDOS 0.35.0, trains are built into GLaDOS as a module: the same
> features, set under **Configure → Modules**, with the departure sensors found by
> themselves. Update GLaDOS, then remove this add-on (Settings → Devices & services →
> GLaDOS trains → Delete) and uninstall it in HACS. While this add-on is installed,
> the built-in module stays off, so nothing is said twice.

An add-on for [GLaDOS](https://github.com/vibribbonee/ha-glados): she tells you which train to catch, gives you a heads-up, and says when to leave.

- **"When's the next train?"** The next trains you can still catch, when to leave home, the platform, delays and cancellations.
- **"Remind me about the train"** or **"tell me when to leave for the 8:12"**: a heads-up before it's time to leave, then "leave now", read by the facility Announcer with one remark from GLaDOS.
- **Live data at the moment it matters.** A delay moves the time to leave. A cancellation is said at once. A replacement bus is said with where it runs and when you arrive, and it's in the morning and bedtime briefing.

It speaks through GLaDOS, so her rules hold: where people are, never while someone sleeps, on Do Not Disturb or during a video. Otherwise it goes to the phones of whoever is home.

## What you need

- [GLaDOS](https://github.com/vibribbonee/ha-glados), set up.
- Train departures as timestamp sensors. Any integration works. With the Dutch Railways (**NS**) integration, its delays, platforms, cancellations and replacement transport are used too.

## Install

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=vibribbonee&repository=ha-glados-trains&category=integration)
[![Add the integration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=glados_trains)

The first button opens this repository in HACS, in your own Home Assistant, ready to download. After the restart, the second starts the setup.

1. Open this repository in HACS (first button), or add `https://github.com/vibribbonee/ha-glados-trains` under ⋮ → **Custom repositories** as an **Integration**. Download **GLaDOS trains** and restart Home Assistant.
2. Add the integration (second button, or **Settings → Devices & services → Add integration → GLaDOS trains**). Pick your train departure sensors, the walk to the station, and how long before leaving you want the heads-up.

Her train tools appear in GLaDOS's own tools (the **GLaDOS** option under your chat agent's **Control Home Assistant**). Remove the add-on and they're gone.

## Development

The tests run next to a GLaDOS core checkout, `../ha-glados` by default (or set `GLADOS_CORE`):

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements_test.txt
.venv/bin/python -m pytest
```

[MIT license](LICENSE). Not affiliated with Valve or NS.
