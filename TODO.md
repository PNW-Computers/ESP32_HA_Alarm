# To-do

The next steps for this project, in order. The bigger picture is in [ROADMAP.md](ROADMAP.md).

**Picking up work (people and AI sessions)**

1. Take the first open item that needs nothing and whose issue has the label `agent-ready`. Only Jon adds that label.
2. Check the item against the current code first. If it's wrong or already done, correct this file instead.
3. One item, one branch, one draft pull request. Put `Closes #<issue>` in it, and move the item to Done here in the same pull request.
4. If an earlier automated pull request is still waiting in this repository, stop. Don't start another.
5. Never merge, release, change secrets or settings, or call something tested that wasn't run. Say what was not tested.
6. Items that need Jon, hardware, Windows, a server, a live deploy or a decision wait for him. Prepare what you can and say so in the issue.

New ideas go in as proposals, at the end, marked "proposal" under From.

Anything that affects how secure the alarm is goes to Jon privately (see [SECURITY.md](SECURITY.md)), never into this file, an issue or a pull request.

## Open

### ALARM-04: The Frigate examples match the current Frigate integration

- **Milestone:** M1
- **Needs:** Jon, server
- **From:** review of Dec 29
- **Why:** Frigate's documentation puts a Frigate event ID in the clip and thumbnail addresses, but the example puts the car sensor's entity name there. The Frigate card has since been renamed Advanced Camera Card. `frigate_nvr_integrate.md` also ends with leftover chat text.
- **Where:** frigate_notify_automate.yaml, frigate_nvr_integrate.md, frigate_live_view.yaml, dashboard.md
- **Done when:** a test notification on Jon's Home Assistant opens the right clip, the card loads under its current name, and the leftover text is gone.
- **Issue:** none yet

### ALARM-05: The car sensor file is complete

- **Milestone:** M1
- **Needs:** Jon
- **From:** review of Dec 29
- **Why:** The file ends with "Remaining Display, SPI, UART, and Sensor blocks from original YAML", and only Jon has the original. Once those blocks are back, ESPHome will still refuse GPIO1 being used twice until both uses say `allow_other_uses: true`. The README calls GPIO43 an internal USB power pin, but LILYGO's pin table doesn't list it as one, so Jon needs to say how it is wired. `ha_automations.yaml` also skips automations 5, 8 and 9: were they left out on purpose?
- **Where:** car_security_tdisplay_s3.yaml, ha_automations.yaml, README.md (wiring table)
- **Done when:** the original blocks are in, without any secrets, `esphome config` accepts the file, it is off `KNOWN_BROKEN`, and Jon has answered the two questions.
- **Issue:** none yet

### ALARM-06: The device files and the Home Assistant files use the same names

- **Milestone:** M2
- **Needs:** Jon, server
- **From:** review of Dec 29
- **Why:** The names in the automations and dashboard are typed by hand. The Checks workflow compares the siren's names with `house_siren_wroom32.yaml`. The car sensor's file isn't complete yet (ALARM-05), so its names aren't compared. A device that Home Assistant already knows keeps its old names.
- **Where:** ha_automations.yaml, zigbee_kill_button.yaml, system_control_card.yaml, dashboard.md, house_siren_wroom32.yaml, car_security_tdisplay_s3.yaml
- **Done when:** a check compares every name used with the names defined, and Jon has confirmed them on his Home Assistant.
- **Issue:** private

### ALARM-07: The commissioning tests are done and written down

- **Milestone:** M2
- **Needs:** Jon, hardware, server
- **From:** README (Testing & Commissioning)
- **Why:** The README lists four tests (radar tuning, sleep and wake, siren time-out, siren from Home Assistant), but nothing records that they were run.
- **Where:** README.md
- **Done when:** each test has a date and a result from Jon's own hardware, with nothing that identifies the car, the address or the network.
- **Issue:** none yet

## Done

- ALARM-01: The dashboard card is valid YAML in both places (Dec 29, 2026)
- ALARM-02: The Zigbee button file holds only its automation, and GPIO14 is the only pin given for the wall button (Dec 29, 2026)
- ALARM-03: "Last Trigger Source" starts as "None" and then keeps its last value (Dec 29, 2026). Seen on a computer with a stand-in relay; ALARM-07 covers the real board.
- ALARM-00: Configuration checks and this roadmap run on GitHub for every pull request (Dec 29, 2026)
