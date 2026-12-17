# Changelog

All notable changes to this project are documented in this file. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.8.3] - 2026-12-17

### Fixed

- Stopped using Home Assistant APIs deprecated for Home Assistant 2027.12, removing the deprecation warnings in the log.

## [0.8.2] - 2026-12-17

### Changed

- The integration now needs Home Assistant 2026.12.2 or later.

## [0.8.1] - 2026-12-16

### Fixed

- `pynortecgo` 0.13.1. Starting a charge failed every time again, because the Nortec Go service stopped
  accepting the app version the client identified itself as.

## [0.8.0] - 2026-11-21

### Added

- A repair issue when the Nortec Go service no longer accepts the integration's app version, telling you to
  update the integration. It goes away by itself once the requests work again. A start refused before any
  payment places no card hold and says so (one that may have left a hold blocks starts, as before), signing
  in shows its own error, and a refused read isn't tried again sooner than usual.

## [0.7.0] - 2026-11-20

### Added

- *Spot price* and *Fees and grid tariff* sensors, which split the current price into the spot price and
  what is added to it, each with lists for today and tomorrow; *Fees and grid tariff* marks the hours where
  the grid tariff is estimated. After the update, the earlier slots of that day have no value in the two new
  sensors until the next day, as the first price read covers the current hour on.

## [0.6.6] - 2026-11-19

### Fixed

- `pynortecgo` 0.12.1. Starting a charge failed every time, because the Nortec Go service stopped accepting
  the app version the client identified itself as.

## [0.6.5] - 2026-11-17

### Fixed

- When the Nortec Go service couldn't be reached or returned an error while the charger was idle, the
  entities stayed unavailable for up to an hour; the integration now tries again within 5 minutes.

## [0.6.4] - 2026-11-16

### Fixed

- `pynortecgo` 0.12.0. The grid tariff from your grid company is used again for the hours beyond those the
  charger prices itself. Energi Data Service started limiting requests, so it had been estimated since about
  7 November. The tariff the integration finds is now stored, so a restart of Home Assistant or a reload of
  the integration doesn't need to fetch it again.

## [0.6.3] - 2026-10-28

### Changed

- `pynortecgo` 0.11.0. In the price forecast, the grid tariff for the hours beyond those the charger prices
  itself now comes from the tariff your grid company publishes on Energi Data Service, instead of an
  estimate. For it, the integration now contacts `api.energidataservice.dk`, with nothing about you, your
  account or your charger (see *Data updates* in the docs). When the tariff can't be found there, it is
  estimated as before.

## [0.6.2] - 2026-10-20

### Changed

- The integration now needs Home Assistant 2026.10.2 or later.

## [0.6.1] - 2026-10-20

### Fixed

- The log no longer warns at every restart that the car's power-delivery state is unknown when the car is
  unplugged or done charging.
- A time out of range in a reply from the service no longer causes an unhandled error:
  - a failed charger read shows the error that the service sent an answer the integration doesn't understand;
  - a failed car or price read keeps its last values and is tried again (a failed car read at setup retries
    the setup);
  - in the charge history, it means no last charge.

## [0.6.0] - 2026-10-02

### Added

- Reconfigure: change the account's email or password from the integration's page, without removing the
  integration. The account must have the same charger.

### Changed

- Turning *Charge* off now holds until the charge is seen to stop. A stop that fails is tried again, at
  most once every 2 minutes, instead of raising an error. After 10 tries or 30 minutes a repair issue tells
  you that the charge may still be running.
- The charger is read every 30 seconds while a stop is waiting.

### Fixed

- A stop asked for right after a start could be lost: at a restart, at a reload, when the start took too
  long to show, or when the charger refused the stop. The car then kept charging.
- A stop is no longer sent while the charger shows as busy but has no charge yet.
- A damaged saved start guard now blocks starts, to be safe, instead of being read as "nothing saved".
- An unexpected error at a start now shows the "Starting the charge failed" message instead of a raw error.
- The repair issue for blocked starts keeps the right text after a restart.

## [0.5.0] - 2026-10-01

### Added

- Icons: the entities that showed Home Assistant's generic icon now have one of their own, and *Charge
  status* shows an icon for each state.

## [0.4.0] - 2026-10-01

### Added

- *Total energy*: the energy the charger has delivered since the sensor was added, kept across restarts. It
  starts at 0 with this update. Use it as the charger's individual device in the Energy dashboard, instead
  of *Energy this charge*.

## [0.3.0] - 2026-10-01

### Changed

- If the car can't be read when the integration starts, the start is tried again until the service answers,
  instead of adding a car device that may not exist. All entities are unavailable until then.
- A car that goes from the account while Home Assistant runs makes its entities unavailable and raises a
  repair notice that offers to remove the car device. Before, the entities kept showing the last data.

### Fixed

- An account without a car no longer keeps an unavailable *Car* device after a failed first car read.
- After a change of car, the car device no longer keeps the old car's brand and model.
- A stop asked for before a restart is no longer lost when the car read is rejected at the start.

## [0.2.0] - 2026-10-01

### Added

- *Cost this charge*: what the open charge costs so far.
- *Last charge cost*: the billed total of the most recent completed charge. Its long-term statistics add
  up what the charges completed from then on cost.

### Changed

- `pynortecgo` 0.7.0. Each charger read makes one more request.
- A start refused because the charger reports an unknown state says so, instead of showing a general
  failure.

## [0.1.2] - 2026-10-01

### Fixed

- The *Refresh* button shows an error when its charger read or its price read fails, instead of succeeding
  silently. A `button.press` step in a script or an automation fails then too.

## [0.1.1] - 2026-09-29

### Fixed

- The release tooling's bump step reports a missing file as an error; no change to the integration.

## [0.1.0] - 2026-09-29

### Added

- Add the integration from the UI with your Nortec Go email and password. Your email and the session are
  stored, never the password.
- Reauthentication: when the session is rejected, Home Assistant asks for the password again.
- If the charger is removed from your Nortec Go account, setup stops with the error "The charger is no
  longer on the Nortec Go account".
- Sensors and binary sensors for [EV Smart Charging](https://github.com/jonasbkarlsson/ev_smart_charging):
  the current total price (spot, fees and grid tariff) in the price data's currency, with today's and
  tomorrow's prices, the car's battery and charge limit, and whether your own car is connected to the
  charger.
- A *Charge* switch that starts and stops charging, guarded against repeated starts that could place extra
  card holds, and shown off right after a stop until the charger follows; a *Charge status* sensor; and a
  repair issue to allow starts again after a failed start.
- A *Refresh* button that reads the charger, the car and the prices right away.
- A failed price read at start-up or at a read time is tried once more 15 minutes later, and an outage logs
  one warning instead of one per read.
- A *Last read* sensor that shows when the charger was last read.
- The charger is read every 30 seconds while a charge is starting or stopping, for about 2 minutes (10 after
  a start) while it can't be read, and right away after turning *Charge* on or off.
- The charger's device name follows a rename in the Nortec Go app.
- Debug logging turned on from the integration's page also covers the `pynortecgo` client, and the docs
  explain debug logging and what to leave out of a bug report.
- *Energy this charge* (kWh) and *Charging power* (kW) sensors for the open charge.
- Setup and read errors show the integration's own texts, not the client library's.
- A diagnostics download for the integration, with your email, the session tokens and the device ID left
  out.

## [0.0.1] - 2026-09-26

### Added

- Initial project skeleton; not usable yet.
