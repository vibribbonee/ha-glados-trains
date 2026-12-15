# Changelog

## 0.4.0

- **Trains moved into GLaDOS.** GLaDOS 0.35.0 and later have trains built in as a module, with the same features. When you run such a GLaDOS, Home Assistant shows a repair notice: remove this add-on and uninstall it in HACS, and the module takes over. Until then this add-on keeps working, and the module stays off.


## 0.3.0

- **Your train, in the morning report.** On a day you leave (a leave time, or a train reminder), the morning says which train fits and when to go: "Your train is the 08:42 to Amsterdam Centraal, platform 1. Leave home at 08:27." It's the first train you can make after your leave time plus the trip to the station, or your reminder's train. A replacement bus is said in the same line. Per person: everyone leaving gets their own.
- The night before, GLaDOS's bedtime briefing already says when to be up for your leave time, from your **Morning routine**.

## 0.2.2

- **Only when you're travelling.** Replacement buses are in the briefing only when someone home has a leave time that day (tomorrow, at bedtime) or a train reminder set. No more trains on a stay-home Sunday.
- **Buses said as buses.** The sentence now starts with them ("No trains between Hoogkarspel and Hoorn today: replacement buses instead"), so a retelling no longer turns them back into a train.

## 0.2.1

- **The train after that has the bus too.** NS gives the route and status only on the first departure. Its "next departure" sensor is a bare time, so it now takes the replacement bus from its own route.
- The train tool says "minutes to the station", not a walk: it might be a bike ride.

## 0.2.0

### Replacement buses
- **She says where the bus is.** From NS's route (bus stops are listed as "Town, stop"): "part of the trip is by replacement bus, from Hoogkarspel to Hoorn, 2 changes, arrives 12:08". This is in the train tool's answer, the heads-up and "leave now".
- **In the briefing, today and tonight.** With GLaDOS 0.10.1 or later, replacement buses are in the morning briefing ("allow extra time") and the bedtime one ("running now; taking the train tomorrow, check the trip").
- "Leave now" says the time to the station rather than calling it a walk, since it might be a bike ride.
