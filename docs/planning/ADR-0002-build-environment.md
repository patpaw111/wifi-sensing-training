# ADR 0002: Firmware build environment on Windows

- Status: Accepted by user on 2026-12-15
- Date: 2026-12-15

## Context
The kit README says ESP-IDF v5.4/v5.5 is needed and describes macOS/Linux firmware building. `firmware/build.py` requires `export.sh` and invokes `bash -c` plus `idf.py`; the local machine is Windows, Docker 29.3.1 is present, WSL status returned access denied, and ESP-IDF was not found on PATH.

## Decision
Prefer ESP-IDF v5.4/v5.5 in Docker for reproducible firmware builds, after checking the official image workflow and ensuring the build output can be shared with Windows. Keep discovery/serial flashing on Windows if the kit's scripts support it; verify port access before choosing this split. Do not install packages or flash until approved.

## Alternatives
- Direct Windows: fewer layers if a compatible Bash and ESP-IDF shell already exist, but the current script explicitly uses Unix `export.sh`, `bash`, and `rm` and no IDF was found on PATH.
- WSL2: Linux-like workflow, but current `wsl --status` is blocked (`E_ACCESSDENIED`); availability must be resolved first.
- Docker: isolated and reproducible, Docker is detected; serial passthrough and image setup add complexity.

## Consequences
Accepted by the user on 2026-12-15. Docker is the selected build environment. RuView stays pinned at v0.8.8. Confirm image/version, volume paths, and serial strategy for a new device before building.

## References
`README.md` setup/requirements; `firmware/build.py:29-61`; local environment checks in `../../PROGRESS.md`.
