# openco

Queryable access to Colombian open data — [datos.gov.co](https://www.datos.gov.co) and [DANE](https://www.dane.gov.co) — as a Python package and CLI.

`openco` pulls datasets from Colombian government data sources, normalizes them, and caches them locally in a queryable form, so a separate project can read the results and build visualizations without re-implementing data access for every source.

## Status

Early scaffolding. No extraction logic yet — the package structure, spec workflow, and repo are set up first; features land as [OpenSpec](https://github.com/Fission-AI/OpenSpec) changes (see `openspec/`).

## Planned data sources

- **datos.gov.co** — the national open data portal, built on Socrata. Every dataset exposes a SODA/SoQL API (`https://www.datos.gov.co/resource/{id}.json`), which covers most DANE datasets too, since DANE publishes many series there.
- **DANE** — no unified REST API. Access is a mix of: datasets DANE mirrors on datos.gov.co (via the Socrata client above), direct file downloads (XLSX/CSV) linked from topic pages on dane.gov.co, and a few dedicated services like the SIPSA SOAP web service for agricultural prices.

## Goals

- A consistent Python API and CLI to discover, query, and extract datasets across these sources.
- Local caching in a queryable format so repeated queries don't re-hit upstream APIs.
- Clean, typed output (JSON/CSV/Parquet) that a downstream visualization project can consume directly.

## Install

```bash
uv sync
```

## Usage

```bash
uv run openco --version
```

More commands land as extraction features are implemented.

## Development

This project uses [uv](https://docs.astral.sh/uv/) for dependency management and [OpenSpec](https://github.com/Fission-AI/OpenSpec) for spec-driven development — new features start as a proposal under `openspec/changes/` before implementation. See `.claude/commands/opsx/` for the Claude Code workflow (`/opsx:propose`, `/opsx:apply`, etc.).

```bash
uv sync              # install dependencies
uv run pytest        # run tests
uv run openco --help # run the CLI
```

## License

MIT — see [LICENSE](LICENSE).
