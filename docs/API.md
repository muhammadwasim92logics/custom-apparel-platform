# API Reference

All API endpoints are local Flask routes and return JSON. The application does not currently use authentication, API keys, CSRF tokens, or cross-origin configuration.

## `POST /api/chatbot`

Sends a visitor message to the rule-based chatbot.

### Request headers

```http
Content-Type: application/json
```

### Request body

```json
{
  "message": "What is the price of football uniforms?"
}
```

### Success response

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
{
  "reply": "Football uniform sets currently start at $60 per set.",
  "links": [
    {
      "label": "View all pricing",
      "url": "/pricing"
    }
  ],
  "suggestions": []
}
```

The `reply`, `links`, and `suggestions` fields are always present in successful responses. `links` and `suggestions` are arrays.

### Validation errors

Missing or non-string messages:

```http
HTTP/1.1 400 Bad Request
```

```json
{
  "error": "A message is required."
}
```

Empty or overlong messages:

```json
{
  "error": "Message must be between 1 and 500 characters."
}
```

### Behavior

The chatbot:

- normalizes whitespace and common misspellings;
- recognizes products, sports, pricing, materials, MOQ, delivery, contact, and website-navigation intent;
- may return exact details for known style codes;
- never guesses the owner's name;
- does not store chat messages.

## `POST /api/estimate`

Saves a pricing-estimator submission.

### Request as JSON

```http
Content-Type: application/json
```

```json
{
  "name": "Alex Morgan",
  "email": "alex@example.com",
  "phone": "+1 555 0100",
  "message": "Please review my team uniform estimate.",
  "estimate": "Football Uniform Set x10",
  "estimate_total": 600
}
```

### Request as form data

The endpoint also accepts `application/x-www-form-urlencoded` data and reads the same field names.

### Success response

```http
HTTP/1.1 200 OK
```

```json
{
  "ok": true
}
```

The server stores the submission under source `estimate` in `backend/submissions.json`.

### Validation error

Name or email omitted:

```http
HTTP/1.1 400 Bad Request
```

```json
{
  "ok": false,
  "error": "Name and email are required."
}
```

## HTML Form Endpoints

These routes accept `POST` form submissions and then redirect back to the page with a flash message.

| Route | Source | Primary fields |
|---|---|---|
| `/quote` | `quote` | name, company, email, program, quantity, phone, message |
| `/contact` | `contact` | name, email, program, message |
| `/faq` | `faq` | name, email, question |

The source and field structure are described in [Data and Storage](DATA.md).

## API Safety Notes

Before exposing the application publicly:

- add CSRF protection to form and API mutations;
- add request-rate limits;
- validate, normalize, and bound every field;
- avoid storing raw personal data unless it is operationally necessary;
- add authentication around any future administrative lead endpoint;
- configure CORS only if a separate frontend must call the API.
