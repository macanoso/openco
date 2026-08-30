---
name: socrata-api
description: SODA/SoQL query reference for datos.gov.co (Socrata) — use when writing or debugging any code that fetches data from datos.gov.co, including DANE datasets mirrored there.
---

# Socrata SODA API (datos.gov.co)

datos.gov.co runs on Socrata. Every dataset has an 8-character resource id split by a dash, e.g. `gt2j-8ykr`, visible in the dataset's URL on datos.gov.co or dev.socrata.com/foundry/www.datos.gov.co/{id}.

## Endpoint

```
https://www.datos.gov.co/resource/{resource_id}.{format}
```

`{format}` is `json` (default, use this), `csv`, or `geojson`.

## Query parameters (SoQL)

All via GET query string:

| Param | Purpose | Example |
|---|---|---|
| `$select` | Columns to return | `$select=fecha,departamento,valor` |
| `$where` | Filter | `$where=departamento='ANTIOQUIA' AND fecha>'2024-01-01'` |
| `$q` | Full-text search across all columns | `$q=cafe` |
| `$order` | Sort | `$order=fecha DESC` |
| `$group` | Group by (use with aggregates in `$select`) | `$group=departamento` |
| `$limit` | Page size, **default 1000 if omitted — always set explicitly** | `$limit=5000` |
| `$offset` | Pagination offset | `$offset=5000` |

Example:

```
https://www.datos.gov.co/resource/gt2j-8ykr.json?$select=fecha,valor&$where=fecha>'2024-01-01'&$order=fecha&$limit=5000
```

## Pagination

There is no `next` link — page manually with `$limit`/`$offset` and stop when a page returns fewer rows than `$limit`. **A result count exactly equal to the default 1000 with no `$limit` set is a red flag for silently truncated data**, not a complete result.

## Auth / rate limits

No auth required for reasonable use, but anonymous requests are throttled more aggressively. Get a free app token from the Socrata portal and send it as header `X-App-Token` to raise limits — recommended for any connector that will run repeatedly, not just ad-hoc queries.

## Discovering a dataset's resource id

Search on https://www.datos.gov.co directly, or https://dev.socrata.com/foundry/www.datos.gov.co/{id} for API-focused dataset pages. The resource id is the last path segment. Always verify a resource id with a live `$limit=5` request before hardcoding it — dataset ids can be retired/replaced across DANE data revisions.

## Column metadata

Fetch `https://www.datos.gov.co/api/views/{resource_id}.json` for full column metadata (types, descriptions) instead of inferring types from a JSON sample, since numeric/date fields often come back as strings in the row data.
