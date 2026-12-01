# Architecture

## Overview

The canonical application follows a small server-rendered MVC-style structure:

```text
HTTP request
    |
    v
backend/app.py
    |
    v
backend/urls.py
    |
    v
backend/views.py
    |
    +--> Jinja templates in frontend/templates/
    +--> backend/chatbot.py
    +--> backend/pricing_data.py
    `--> backend/storage.py
             |
             v
       backend/submissions.json
```

Frontend behavior is added with the static files in `frontend/static/`. Flask serves this directory automatically at `/static/...`.

## Core Modules

### `backend/app.py`

Creates the Flask application, assigns template and static directories, sets the session secret, registers routes, and exposes the local development entry point on port `5000`.

The development server starts with debugging enabled. This entry point is suitable for local development, not production.

### `backend/urls.py`

Centralizes route registration. It maps URL paths to view functions and declares HTTP methods for API and form endpoints.

### `backend/views.py`

Contains both page handlers and API handlers. It:

- renders Jinja templates;
- defines fashion categories and sport product listings;
- builds the pricing payload;
- validates estimate and chatbot requests;
- maps quote, contact, and FAQ form fields;
- saves submissions through `backend/storage.py`;
- redirects form submissions after success;
- aborts unknown fashion categories with `404`.

### `backend/pricing_data.py`

Defines the pricing catalog used by `/pricing` and the uniform-price chatbot responses. It builds a payload containing:

- supported sports;
- group labels;
- catalog items;
- starting-price bundles;
- sport-specific extras;
- a combined item list for client-side search.

Pricing is presentation and estimate data. An exact quote requires the quote workflow and should not be assumed to be a binding offer.

### `backend/chatbot.py`

Answers visitors using normalized text and ordered regular-expression rules. It can return:

- a text reply;
- internal or external links;
- suggested follow-up buttons;
- exact style-code fabrication details.

It does not call an external AI model or persist chat conversations.

### `backend/storage.py`

Loads and appends JSON records in `backend/submissions.json`. It uses UTC timestamps and catches invalid JSON or file read errors by returning an empty list.

Storage is single-process, append-after-read behavior. It is not designed for concurrent workers, horizontal scaling, or transactional guarantees.

## Templates

`frontend/templates/base.html` contains the global navigation, footer, shared styles, and global scripts. Page templates extend this base and provide page-specific metadata and content.

Key template groups:

| Area | Templates |
|---|---|
| Global shell | `base.html`, `product_listing.html` |
| Company | `index.html`, `about.html`, `how.html` |
| Sports | `sports.html` and `sports_*.html` |
| Fashion | `fashion.html`, `fashion_category.html` |
| Commerce | `catalog.html`, `collections.html`, `pricing.html`, `team_stores.html` |
| Conversion | `quote.html`, `contact.html`, `faq.html` |
| Support/legal | `sizing.html`, `terms.html`, `privacy.html` |

## Static Assets

Relevant frontend assets include:

- `kynetic.css` - primary visual system;
- `style.css` - additional shared styles;
- `chatbot.css` / `chatbot.js` - chat widget;
- `pricing.js` - search, quantity, estimate, and submission behavior;
- `main.js` - shared navigation and interface behavior;
- `fonts/` - locally hosted Barlow fonts;
- `products/uniforms/` - sport uniform SVG artwork;
- `favicon.svg` - site icon.

## Request Flow

### Page request

1. Flask receives a route such as `/sports/football`.
2. `backend/urls.py` dispatches to the matching view.
3. The view collects template variables.
4. Jinja extends `base.html` and renders `frontend/templates/`.
5. The browser loads static assets from `/static/...`.

### Quote or contact request

1. The browser submits a regular HTML form.
2. Flask reads `request.form`.
3. `save_submission()` appends a JSON record.
4. Flask flashes a success message.
5. The browser is redirected to the same page, preventing duplicate resubmission on refresh.

### Estimate request

1. `pricing.js` builds selected quantities and totals.
2. The browser posts JSON to `/api/estimate`.
3. The server validates name and email.
4. The estimate is stored as an `estimate` submission.
5. The API returns `{ "ok": true }` or a validation error.

### Chat request

1. `chatbot.js` posts up to 500 characters to `/api/chatbot`.
2. `answer_question()` normalizes the message and applies chatbot rules.
3. The server returns reply text, links, and suggestions.
4. The widget adds the response to the conversation and rerenders suggestions.

## Standalone Legacy Files

The root `index.html`, `style.css`, and `main.js` form an older standalone prototype. They are not integrated into Flask URL handling and do not share its Jinja or JSON lead workflow. They should be documented, archived, or removed deliberately before a repository cleanup.
