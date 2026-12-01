# Texleath Industries

**Custom Sportswear, Fashion, and Team Manufacturing Platform**

<p>
  <a href="#quick-start"><strong>Quick start</strong></a>
  · <a href="#features"><strong>Features</strong></a>
  · <a href="#project-structure"><strong>Project structure</strong></a>
  · <a href="#documentation"><strong>Documentation</strong></a>
</p>

Texleath Industries is a responsive manufacturing and lead-generation website built with Flask, Jinja templates, HTML, CSS, and JavaScript. It presents sportswear and fashion categories, interactive pricing, product catalogs, team-store information, sizing guidance, contact and quote forms, and an in-site customer-assistance chatbot.

The application is intentionally framework-light: pages are rendered on the server, UI behavior is enhanced with vanilla JavaScript, and leads are currently persisted in a local JSON file. It can be run locally without a database or frontend build step.

## Features

- **Complete commercial content:** company, process, collections, catalog, team stores, FAQ, sizing, terms, and privacy pages.
- **Sport-specific catalog:** football, baseball/softball, basketball, soccer, volleyball, lacrosse, wrestling, track and field, hockey, cheer, rugby, and flag football.
- **Fashion catalog:** leather goods, hoodies, T-shirts, polos, outerwear, bottoms, headwear, and accessories.
- **Interactive pricing:** sport tabs, item search, quantity steppers, estimated totals, and an exact-quote handoff.
- **Lead capture:** quote, contact, FAQ, and estimate submissions.
- **Website chatbot:** a rule-based assistant for products, pricing, materials, minimum orders, location, contact details, and page discovery.
- **Responsive presentation:** desktop navigation, mobile drawer, fixed chat widget, and mobile estimate summary.
- **Accessible foundations:** semantic templates, labels, keyboard-oriented controls, and skip navigation.

## Technology Stack

| Area | Technology |
|---|---|
| Application server | Python 3.10+ and Flask |
| Templates | Jinja 3 |
| Frontend | HTML5, CSS, vanilla JavaScript |
| Lead storage | Local JSON file |
| Testing | Python `unittest` |
| Development server | Flask development server |

## Quick Start

### Prerequisites

- Python 3.10 or newer
- `pip`
- A virtual environment is recommended

### Windows

```powershell
cd "C:\path\to\19. Zishan Ali Website"
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m backend.app
```

Open `http://127.0.0.1:5000`.

The existing project helper is also available:

```powershell
.venv\Scripts\python.exe -m backend.app
```

### macOS / Linux

```bash
cd "/path/to/19. Zishan Ali Website"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m backend.app
```

## Configuration

No environment variables are required for local development.

`backend/app.py` reads `FLASK_SECRET_KEY`. Without a configured secret, it generates a temporary random key. When started with `python -m backend.app`, the development server reads `FLASK_DEBUG` and enables debug mode only for `1`, `true`, or `yes`. Before production deployment:

1. Set a unique `FLASK_SECRET_KEY` environment variable. Local development generates a temporary random key when it is not set; sessions will not survive application restarts.
2. Keep `FLASK_DEBUG` unset in production. It controls debug mode only for the `python -m backend.app` development-server entry point.
3. Use a production WSGI server.
4. Replace or augment local JSON storage with a database.

See [Production Deployment](docs/DEPLOYMENT.md) for the current limitations and recommended next steps.

## Running Tests

```bash
python -m unittest discover -s tests -v
```

The tests cover application secret configuration, chatbot intent handling, and chatbot API validation. The test suite uses Flask's test client and does not require a running server.

## Project Structure

```text
.
|-- backend/
|   |-- app.py             # Flask application setup and entry point
|   |-- urls.py            # Route registration
|   |-- views.py           # Page and API handlers
|   |-- chatbot.py         # Rule-based chatbot responses
|   |-- pricing_data.py    # Sports, catalog, bundles, and pricing helpers
|   |-- storage.py         # Local JSON lead persistence
|   `-- submissions.json   # Runtime submissions file; ignored by Git
|-- frontend/
|   |-- templates/         # Jinja page templates
|   `-- static/            # CSS, JavaScript, fonts, favicon, and SVG artwork
|-- tests/
|   `-- test_chatbot.py    # Chatbot unit and API tests
|-- How to Run/
|   `-- run.txt            # Existing Windows launch command
|-- docs/
|   |-- ARCHITECTURE.md
|   |-- API.md
|   |-- DATA.md
|   `-- DEPLOYMENT.md
|-- index.html             # Standalone legacy prototype
|-- style.css              # Legacy prototype styles
|-- main.js                # Legacy prototype behavior
`-- requirements.txt
```

The `backend/app.py` application is the canonical website implementation. The root `index.html`, `style.css`, and `main.js` are a separate standalone prototype and are not loaded by Flask routes.

## Documentation

- [Architecture](docs/ARCHITECTURE.md) - request flow, modules, and implementation boundaries
- [API Reference](docs/API.md) - estimate and chatbot endpoints
- [Data and Storage](docs/DATA.md) - pricing data model and submission format
- [Production Deployment](docs/DEPLOYMENT.md) - configuration, hosting, security, and migration guidance

## Routes

| Route | Purpose |
|---|---|
| `/` | Homepage |
| `/about`, `/how` | Company and process |
| `/sports` | Sportswear overview |
| `/sports/football`, `/sports/flag-football` | Football and flag football |
| `/sports/basketball`, `/sports/baseball-softball`, `/sports/baseball` | Basketball and baseball/softball (including alias) |
| `/sports/soccer`, `/sports/volleyball`, `/sports/lacrosse` | Soccer, volleyball, and lacrosse |
| `/sports/wrestling`, `/sports/track-field`, `/sports/track` | Wrestling and track & field (including alias) |
| `/sports/hockey`, `/sports/cheer`, `/sports/rugby` | Hockey, cheer, and rugby |
| `/fashion` | Fashion overview |
| `/fashion/leather-jackets`, `/fashion/hoodies-sweatshirts` | Leather goods and hoodies |
| `/fashion/t-shirts-polos`, `/fashion/outerwear-varsity` | T-shirts/polos and outerwear |
| `/fashion/bottoms-joggers`, `/fashion/headwear-accessories` | Bottoms and accessories |
| `/catalog` | Product catalog |
| `/pricing` | Interactive price estimator |
| `/team-stores` | Team-store information |
| `/faq`, `/contact`, `/quote` | Customer questions and lead forms |
| `/sizing` | Sizing guide |
| `/terms`, `/privacy` | Legal pages |
| `/api/estimate`, `/api/chatbot` | JSON APIs |

## Data and Privacy

Form submissions are stored in `backend/submissions.json` with a UTC timestamp and source label. This file can contain personal information such as names, email addresses, and messages. It must not be committed to a public repository when it contains real submissions.

Keep production submissions in private storage and apply appropriate retention, backup, access-control, consent, and deletion policies. Add a database-backed implementation before public or high-traffic deployment.

## Contributing

1. Create an isolated branch.
2. Make focused changes.
3. Add or update tests for chatbot behavior and request handling.
4. Run the test suite.
5. Review templates at desktop and mobile widths.
6. Do not commit `.venv`, generated caches, or real submission data.

## License

No license file is currently included. The repository owner retains the default copyright; public visibility alone does not grant permission to reuse the code or assets. Add a license only after confirming the rights and intended terms for the complete project.
