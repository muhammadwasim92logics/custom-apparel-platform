# Production Deployment

The Flask development server in `backend/app.py` is not the recommended production server. It is intended for local development and testing.

## Deployment Checklist

Before a public release:

- keep `FLASK_DEBUG` unset (the local `python -m backend.app` entry point enables debug only for `1`, `true`, or `yes`);
- set a unique, high-entropy `FLASK_SECRET_KEY`;
- serve with Gunicorn, uWSGI, or a managed Flask platform;
- configure HTTPS;
- migrate submissions to a database;
- store runtime data outside the repository;
- add form CSRF protection;
- add API rate limiting;
- add structured logging;
- add health/readiness monitoring;
- configure backups and privacy retention;
- review the chatbot and published contact details;
- validate responsive behavior and route 404 behavior.

## Environment Configuration

The application reads configuration from environment variables:

```env
FLASK_SECRET_KEY=replace-with-a-long-random-value
```

Set the key in the hosting provider's secret manager; do not commit it to source control. If `FLASK_SECRET_KEY` is missing, the application generates a temporary random value at startup. This is convenient for local development, but production must set a stable secret or signed sessions will be invalidated after restarts.

The development server's debug mode is disabled by default. The `FLASK_DEBUG` variable affects only the `python -m backend.app` entry point; a WSGI server such as Gunicorn does not use this variable to enable Flask debug mode. Do not enable debug mode in production.

## Example: Gunicorn on Linux

Install dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install gunicorn
```

Start the app:

```bash
gunicorn --bind 0.0.0.0:8000 "backend.app:app"
```

Set `FLASK_SECRET_KEY` in the environment before starting the process. Use this process behind a reverse proxy such as Nginx, Caddy, or a managed platform load balancer.

## Static Assets

Flask serves files from `frontend/static/`. This is adequate for small deployments, but high-traffic or CDN-backed hosting should:

- serve static assets through a CDN or web server;
- set cache headers for fonts, CSS, JavaScript, and SVG files;
- hash or version assets for cache invalidation if filenames change.

Do not expose the `.venv` directory or repository internals.

## Storage

The current local JSON file can be lost during container restarts or deployment rollouts. It also cannot safely handle concurrent writes across several application instances.

Use a managed database and private object/storage system for production submissions. Configure:

- automated backups;
- least-privilege database credentials;
- TLS for database connections;
- a retention and deletion policy;
- encrypted storage when required;
- monitoring and export controls.

## Security

The following features are not sufficient for an internet-facing deployment:

- built-in Flask session support without secure cookie configuration;
- local JSON storage;
- no CSRF protection;
- no rate limits;
- no authentication for future lead administration;
- no server-side spam validation.

Add server-side validation for every lead form and chatbot request. Add rate limiting and spam controls, especially for estimate and quote submissions.

Set secure session and response headers as appropriate:

```text
Secure cookies
HttpOnly session cookies
SameSite cookie policy
Content-Security-Policy
X-Content-Type-Options
Referrer-Policy
Frame protection or CSP frame-ancestors
```

The exact CSP must be compatible with the existing Google Fonts and inline styles/scripts used by the templates.

## Health Checks

Before adding a load balancer, add a dedicated health endpoint that performs a lightweight process check. Database readiness should be monitored separately.

No health endpoint is currently implemented.

## Hosting Notes

The repository needs the project root as the working directory because `backend/app.py` uses relative template and static folder paths. The application should start with `backend.app:app` or `python -m backend.app`.

Do not deploy the `.venv` directory or Python cache files.
