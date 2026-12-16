# PRD — WiFi CSI Presence and Activity (single ESP32-S3)

Date: 2026-12-15
Status: Accepted scope for the current research stages

## Goal
Use one ESP32-S3 DevKitC-1 N16R8 as a WiFi CSI receiver, with the 2.4 GHz router as transmitter, to explore presence and coarse activity detection in a 3 × 4 m room. Show live CSI-derived signals locally, record labeled sessions, and report honest baseline metrics before any tuning.

## In scope
- Preserve the kit's MIT notice and pin RuView firmware at v0.8.8.
- Adapt the kit to one receiving node and router-to-node CSI link.
- Simple Signals visualization and raw-session logging, without RuView dashboard.
- Session-separated evaluation for empty, sitting, standing, walking; report confusion matrix, precision, recall, F1, accuracy, baselines, false alarms/hour and latency where measurable.
- MQTT only after the user explicitly approves baseline results.

## Out of scope
RuView website/dashboard, web Rust/SvelteKit, STB deployment, Cloudflare, pose estimation on STB, UI redesign, extra sensing nodes, and MQTT before accuracy approval. Webcam video must not be stored or uploaded.

## Constraints and acceptance
- No secrets in repository or chat; local password file remains outside repo; config and secrets ignored by Git.
- No flash/erase, package installation, network/router changes or risky physical test without explicit approval.
- Firmware build must use ESP-IDF 5.4 or 5.5 and RuView v0.8.8.
- Stage 1 ends only after stable CSI reaches the computer for 10 minutes (>=10 packets/s average); Stage 2 requires user-confirmed live changes, valid logger output, and 30-minute stability.
- Baseline train/test must be separate sessions; never report accuracy without held-out data.

## Assumptions to verify
2.4 GHz SSID is `WIFI GRATIS 4G`; password is already in `D:\coding\skripsi\pw_wifi.txt` and must not be opened by the assistant. Room layout and router placement are as stated by the user. Computer LAN IP and UDP port remain to be confirmed/measured.

## Open decisions
Build environment, single-node adaptation plan, GitHub repository ownership/workflow, and exact data collection protocol require user review before implementation.
