---
name: dane-data-access
description: Decision guide for pulling data from DANE (Colombia's statistics agency), which has no unified REST API — use before writing a connector for any DANE-published series to pick the right access path.
---

# Accessing DANE data

DANE (Departamento Administrativo Nacional de Estadística) does **not** expose one unified REST API. Access is per-dataset. Check in this order:

## 1. Is it mirrored on datos.gov.co?

DANE publishes many of its series (SECOP, census extracts, price indices, etc.) as Socrata datasets on datos.gov.co. If so, use the [socrata-api](../socrata-api/SKILL.md) skill — it's the most reliable, queryable path. Always check here first.

## 2. Direct file downloads from dane.gov.co

Most DANE statistical series (PIB, IPC, employment, etc.) are published as XLSX/CSV/ZIP files linked from topic pages under `https://www.dane.gov.co/index.php/estadisticas-por-tema/...`. There is **no stable, versioned API for these** — file URLs change with each release and naming isn't fully consistent across periods.

- A connector for these needs to: locate the current topic page, parse it (or a known download-index page) for the current file link, download, and parse the spreadsheet — don't hardcode a file URL, it will go stale.
- Expect messy spreadsheets: merged header cells, footnotes inside data ranges, Spanish column names, multiple sheets per file. Always inspect a real downloaded file before writing a parser.

## 3. Dedicated services (rare, verify before assuming)

A few DANE domains have their own service instead of a flat file, e.g. **SIPSA** (agricultural wholesale prices), which is a **SOAP** web service (not REST):

- WSDL: `http://appweb.dane.gov.co/sipsaWS/SrvSipsaUpraBeanService?WSDL`
- Requires a SOAP client (e.g. Python `zeep`), not a plain HTTP GET.

Don't assume another DANE sub-domain has a similar service without checking its specific page — these are documented individually, not consistently.

## 4. Microdata / census

Detailed microdata (not aggregate series) lives at `microdatos.dane.gov.co`, often via REDATAM, which has its own access model and licensing (some datasets require a request/registration). Treat this as a separate, heavier-weight integration — don't conflate it with the open aggregate series above.

## Rule of thumb for openco

Before specifying or implementing a DANE connector: confirm which of the four paths above applies to *that specific dataset* by checking the live source. Never assume a DANE dataset follows the same pattern as another DANE dataset — access method varies per series.
