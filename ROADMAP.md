# Roadmap

A car alarm made of a sensor in the car and a siren in the house, tied together by ESPHome and Home Assistant, for people who run their own Home Assistant.

Last checked against the code: Dec 29, 2026. The next steps, in order, are in [TODO.md](TODO.md).

## Where it stands

**Works, with proof:**

- `house_siren_wroom32.yaml` is a valid configuration: `esphome config` accepts it (ESPHome 2026.12.3, run on Dec 29, 2026). The Checks workflow repeats this with the current release. It wasn't compiled for the ESP32 or put on a board.
- The siren's logic ran as a program on a computer, with a stand-in relay and a shorter time-out (Dec 29, 2026): the Home Assistant action turns it on, the wall button turns it off, and it turns itself off however it was turned on.
- `ha_automations.yaml` and the Frigate files are readable YAML. Home Assistant itself hasn't checked them.

**Not proven yet:**

- Anything on real hardware. The README's four commissioning tests have no recorded result in this repository.
- The car sensor. Its published file stops before the display, radar and battery parts, so it can't be built from here.

## Milestones

### M1: What is published can be used

Someone can copy any file from this repository and it loads.

- **Status:** in progress
- **Done when:** the Checks workflow passes with nothing on its list of known broken files.

### M2: The whole system is proven on real hardware

The car unit, the siren and Home Assistant work together, with dated results.

- **Status:** not started
- **Done when:** Jon has run the README's commissioning tests on his own setup and the results are in the repository.

## Later

Ideas with no order yet. Nobody starts these until they move into a milestone.

- A `secrets.example.yaml` listing the six secrets the ESPHome files expect (proposal)
