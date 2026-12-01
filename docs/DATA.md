# Data and Storage

## Pricing Data

The primary pricing catalog is implemented in `backend/pricing_data.py`.

### Main structures

| Structure | Purpose |
|---|---|
| `PRICING_SPORTS` | Ordered list of sport tabs |
| `PRICING_GROUPS` | Game, training, bag, and fanwear section labels |
| `BUNDLES` | Sport bundle starting prices |
| `EXTRAS` | Shared and sport-specific add-ons |
| `SPORT_CATALOG` | Product names and starting prices by sport and group |

### Generated payload

`build_pricing_payload()` creates:

- `sports`: all supported sport names;
- `bySport`: groups and starting item for every sport;
- `allItems`: flattened records for client-side search.

An item typically has:

```json
{
  "key": "football-uniforms-Football Jersey",
  "label": "Football Jersey",
  "from": 35,
  "sport": "Football",
  "group": "Game Uniforms"
}
```

Bundle items can include `deal` and `note` values.

## Updating a Price

1. Open `backend/pricing_data.py`.
2. Update the relevant tuple in `SPORT_CATALOG`.
3. Update `BUNDLES` when a starting bundle changes.
4. Update `EXTRAS` for a shared or sport-specific add-on.
5. Run the tests and manually verify `/pricing?sport=<sport>`.
6. Review matching marketing copy and chatbot text for consistency.

The `?sport=` query parameter is normalized for matching. Unknown or omitted values default to the first sport in `PRICING_SPORTS`.

## Submission Storage

The application persists submissions using `backend/storage.py` in `backend/submissions.json`.

Each record follows this shape:

```json
{
  "source": "quote",
  "created_at": "2026-09-10T11:56:34.155063+00:00",
  "payload": {
    "name": "Sample User",
    "company": "Sample Company",
    "email": "user@example.com",
    "program": "Textile Program",
    "quantity": "50",
    "phone": "+1 555 0100",
    "message": "Sample inquiry"
  }
}
```

`created_at` uses timezone-aware UTC ISO 8601 format.

## Submission Sources

| Source | Trigger |
|---|---|
| `estimate` | `/api/estimate` |
| `quote` | `/quote` POST |
| `contact` | `/contact` POST |
| `faq` | `/faq` POST |

## Storage Limitations

The JSON approach is suitable for a prototype or low-volume local deployment. It has important limitations:

- no atomic multi-process writes;
- no database constraints or schemas;
- no lead lifecycle or audit workflow;
- no encryption at rest;
- no role-based access;
- no concurrent-worker safety guarantee;
- larger datasets require loading the complete file.

Do not commit real submissions to GitHub. `.gitignore` excludes `backend/submissions.json`, and a deployment should keep runtime data outside the source tree or in a private volume.

## Recommended Database Migration

For production, create a `submissions` table with at least:

- UUID primary key;
- source;
- contact name and email;
- optional company, phone, program, quantity, and message;
- estimate details;
- UTC creation timestamp;
- processing status;
- privacy-consent metadata if legally required.

Add unique constraints only where appropriate, do not expose raw submissions publicly, and provide secure export and deletion operations.
