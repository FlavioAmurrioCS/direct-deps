# direct-deps

[![Tests](https://github.com/FlavioAmurrioCS/direct-deps/actions/workflows/main.yaml/badge.svg?branch=main)](https://github.com/FlavioAmurrioCS/direct-deps/actions/workflows/main.yaml?query=branch%3Amain)
[![PyPI - Version](https://img.shields.io/pypi/v/direct-deps.svg)](https://pypi.org/project/direct-deps)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/direct-deps.svg)](https://pypi.org/project/direct-deps)

## Introduction

A utility that analyzes a Python project and its virtual environment to list its
direct dependencies, so you can compare them with the ones you declare.

It needs Python 3.11 or newer. Version 0.0.5 is the last one that runs on
Python 3.10.

The tool automatically detects common virtual environment setups including:

- Current activated virtual environment (`$VIRTUAL_ENV`)
- Local `.venv` or `venv` directories
- Hatch environments
- Pipenv environments

## Installation

Installation is optional. `uvx` and `pipx run` run `direct-deps` without it.

```console
# Optional: Install globally
pipx install direct-deps

# or
uv tool install direct-deps
```

## Usage

`direct-deps` has three subcommands: `check`, `extract-imports` and
`find-package`. `uvx` and `pipx run` are the recommended ways to run them.
Each of the first two takes one or more files or directories, and scans
directories recursively.

### `check` (primary)

Lists your project's direct dependencies. It finds the project's virtual
environment by itself:

```bash
# Using uvx (uv's tool runner)
uvx direct-deps check .

# Using pipx
pipx run direct-deps check .

# Or analyze specific directories
uvx direct-deps check src
uvx direct-deps check tests
```

To split packages and dev-packages you can do the following.

```bash
# Sample Project Structure
├── pyproject.toml
├── src
│   └── comma-cli
│       └── ...
└── tests
    └── ...
```

```bash
$ uvx direct-deps check src
persistent-cache-decorator
requests
rich
setuptools-scm
typedfzf
typer

$ uvx direct-deps check tests
pytest
runtool
tomlkit
typer

# So my [project.dependencies] would be:
[project]
dependencies = [
  "persistent-cache-decorator",
  "requests",
  "rich",
  "setuptools-scm",
  "typedfzf",
  "typer",
]

# And my [project.optional-dependencies.dev] would be this. typer is already a
# main dependency, so it isn't listed again:
[project.optional-dependencies]
dev = [
  "pytest",
  "runtool",
  "tomlkit",
]
```

### `extract-imports`

Lists every unique top-level import in files or directories. `check` looks these
up in your environment. Run it when a package is missing from the `check`
output. It leaves out standard-library modules unless you pass
`--include-builtin`, and scans notebooks with `--include-jupyter`.

```bash
$ uvx direct-deps extract-imports src
persistent_cache_decorator
requests
rich
typedfzf
typer
```

### `find-package`

Prints the packages that provide one or more import names, from your
environment's metadata. Use it when the two names differ, as with `PyYAML`, which
provides `yaml`.

```bash
$ uvx direct-deps find-package yaml requests
PyYAML
requests
```

## Limitations

`direct-deps` reads `import <package>` and `from <package> import ...`
statements, and finds the package names in your virtual environment. It doesn't
list packages that your code never imports, such as plugins (`pytest-cov`) and
command-line tools (`ruff`, `pre-commit`).

## License

`direct-deps` is distributed under the terms of the [MIT](https://spdx.org/licenses/MIT.html) license.
