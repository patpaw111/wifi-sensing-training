# ADR 0003: Manual, session-separated baseline logging

- Status: Adopted for baseline preparation
- Date: 2026-12-17

## Context

The study needs explicit labels (`empty`, `sit_still`, `stand_still`, `walk`, and optionally `fall`) attached to individual CSI trials, with training and held-out test sessions separated by time. The existing Movement page derives its main labels from webcam pose and uses different names/classes; its fall row is manual but is coupled to the Movement model. The bundled `kit/evaluate.py` reads `data/movement.npz`, which is not the current BW40 CSI dataset. Reusing those labels or scores would mix different data paths and could misstate baseline performance.

## Decision

Use `kit/record_baseline.py`, a small standard-library command-line collector, to call the existing local `/api/trial/start`, `/api/trial/finish`, and `/api/trial/invalid` endpoints. It attaches manual label, split, position, and trial ID to raw 40 MHz CSI rows in the server CSV; it does not use the webcam, train the Movement model, or send a model to the ESP32. Record 12 seconds per trial, target 10 valid trials per class in each split (20 per class total), balance three positions, and mark a trial invalid if the accepted CSI stream pauses for more than 2 seconds. Start the test split only after training counts are complete, the dedicated evaluator exists, and the test begins in a different local hour or day. Fall remains optional and gated by explicit approval, a thick mat, and a companion.

## Consequences

- Session membership is auditable from `trial_id`, `split`, `position`, `session_id`, `trials.csv`, and a local `baseline-runs/<run_id>.json` manifest containing per-label participant count and room context.
- Raw CSI remains local under ignored `data/`.
- `kit/evaluate_baseline.py` is the dedicated evaluator; it is standard-library-only and fixed before test collection. It uses 1.5-second windows with 0.5-second hop, mean/std/mean-absolute-change features from 52 amplitudes, train-only standardization, fixed k=7 nearest neighbors, and majority vote per trial. It rejects invalid duration/format/gap trials, requires 10 valid trials per class and split with a different local hour/day, and refuses to overwrite a dated report. Do not run the bundled `kit/evaluate.py` for this baseline.
- No trial collection begins until the user starts the collector and performs/labels each safe activity.

## Alternatives

1. Reuse the Movement page's camera labels: rejected because the labels/classes and recording/model path do not match the requested manual CSI baseline.
2. Change firmware to train on-board: rejected because this stage evaluates computer-collected CSI and user asked for MQTT only after baseline approval.
3. Manual CSV trials through the existing local logger: selected as the smallest path that preserves labels and session boundaries.
