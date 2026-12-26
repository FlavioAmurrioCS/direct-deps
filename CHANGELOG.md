# direct-deps Change Log

## v0.1.2 - 2026-12-26

### Fixed

- The package includes the `LICENSE` file. It was missing from the wheel before.

## v0.1.1 - 2026-12-26

### Fixed

- `check` and `find-package` find packages that are a single `.py` file, such as `typing-extensions`.
- `direct-deps` finds the packages in a virtual environment on Windows. It also reads source files and package metadata as UTF-8 on every system.

## v0.1.0 - 2026-12-26

### Changed

- `direct-deps` now requires Python 3.11 or newer. Users on Python 3.10 can stay on v0.0.5.

## v0.0.5 - 2026-05-26

Releases up to v0.0.5 came before this changelog. Their notes are on the
[GitHub releases page](https://github.com/FlavioAmurrioCS/direct-deps/releases).
