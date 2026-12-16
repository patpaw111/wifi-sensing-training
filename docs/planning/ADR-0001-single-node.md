# ADR 0001: Single-node CSI adaptation

- Status: Accepted by user on 2026-12-15
- Date: 2026-12-15

## Context
The source kit configures multiple board MACs and uses router-to-board and board-to-board links. The study has one ESP32-S3 receiver, so valid sensing is router → node 1 only. Room mapping and the bundled movement evaluation assume multiple links and should not imply spatial coverage from one link.

## Decision
Keep the upstream kit as the base and RuView firmware pinned to v0.8.8. Make the smallest adaptation: allow exactly one configured board, keep router BSSID filtering and per-frame transmitter MAC tagging, display the single router link and packet/RSSI/CSI signals, and hide/disable Room map. Do not claim movement classification accuracy until the single-link baseline is measured.

## Consequences
Accepted by the user on 2026-12-15. Lower maintenance burden and preserve upstream attribution. Multi-link calibration and README scores will not transfer. The one-link model and activity classes need independent evaluation; the existing movement page's three-link wording and assumptions need review before enabling it.

## Alternatives
1. Keep three-board assumptions: incompatible with available hardware.
2. Replace the kit wholesale: unnecessary scope and harder provenance.
3. Minimal one-node adapter: selected.

## References
`kitconfig.py:17-26,45-50`; `firmware/build.py:41-49`; `kit/server.py:8,36-40,571`; `kit/web/room.html:56,84-113`; `kit/web/movement.html:371`; `kit/evaluate.py:8,16,47-59`; `firmware/ruview-v0.8.8-kit.patch`.
