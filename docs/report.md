# Mini Project 4.1 — Report

_Draft. Sections are filled in as the build progresses (final pass in step 9)._

## Part A — MQTT publish/subscribe

### Design notes

- **Retained readings.** The publisher retains every temperature reading, not only the first.
  This still satisfies procedure step 5 (the first reading is retained) and matches the Expected
  Observations, where a restarted dashboard shows the *last* retained reading rather than a stale
  first one. The literal behaviour is available with `--retain-first-only`.
- **Ungraceful disconnect on Windows.** Killing the publisher with `Stop-Process -Force` ends the
  process, and Windows closes its TCP socket. The broker sees the connection drop without an MQTT
  DISCONNECT packet and publishes the LWT **immediately**, rather than after the keep-alive timer
  expires (1.5 × keep-alive = 15 s here), as described in procedure step 10. Both are ungraceful
  disconnects and both trigger the LWT; the keep-alive path is the one seen when the network
  disappears silently (power loss, radio failure) and no socket close ever reaches the broker.

## Part B — LPWAN link-budget comparison

_To be completed in steps 6–7._
