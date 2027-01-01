# MOCCA – Digital Marketplace

MOCCA is a Django marketplace foundation for physical products, digital downloads, courses, professional services, careers, community discussions, bookings and utilities.

## Current functionality

- Django account registration, login and logout
- Member dashboard and membership plan requests
- Vendor application and administrator approval
- Admin-managed products, courses, lessons, services, jobs and utility tools
- Public marketplace category pages and product/course detail pages
- Community discussion posts with administrator moderation
- Booking requests
- SQLite for local development and PostgreSQL configuration for deployment
- Responsive marketplace homepage and navigation

## Important MVP limitations

This repository is a working MVP, not yet a complete commercial marketplace. Cart and checkout, payment gateway integration, shipping, refunds, automated seller payouts, paid course enrolment, private purchaser downloads, email verification and advanced seller self-service are not yet implemented. Do not accept real payments through this version.

## Local development (Windows / VS Code)

Install Python 3.11 or newer and VS Code. Open the project folder in VS Code and run:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks virtual-environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

Copy `.env.example` to `.env` and set a private development secret. Then:

```powershell
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Website: http://127.0.0.1:8000/  
Admin: http://127.0.0.1:8000/admin/

## Initial administration

1. Sign in at `/admin/`.
2. Add membership plans.
3. Add categories for the Store, Digital and Education divisions.
4. Add products, courses, services, jobs and utility tools.
5. Set content to Published where applicable.
6. Review vendor applications under Vendor Profiles.
7. Review subscription requests under Subscriptions.

Membership activation is currently a manual administrator workflow. It is not proof of payment.

## Production deployment

Use a managed PostgreSQL database and persistent/private object storage for uploaded media. Configure secrets and environment variables in the hosting provider.

Typical build command:

```bash
pip install -r requirements-render.txt && python manage.py collectstatic --noinput && python manage.py migrate
```

Start command:

```bash
gunicorn config.wsgi:application
```

Set `DEBUG=False`, a unique `SECRET_KEY`, the production `ALLOWED_HOSTS`, `DATABASE_URL` and HTTPS/CSRF trusted origins. Back up the database and uploaded media.

## Before commercial launch

- Implement cart, checkout, order lifecycle, payment signature verification and idempotent webhooks.
- Implement refunds, shipping (for physical products) and a seller settlement ledger.
- Enforce seller ownership checks on every seller create/edit/delete endpoint.
- Restrict digital downloads to verified purchasers using private storage and expiring links.
- Add email verification, password reset, rate limiting and stronger administrator security.
- Publish privacy, terms, seller, refund and grievance policies.
- Review Indian tax, consumer-protection and marketplace obligations with qualified professionals.
- Test access control, upload limits, backups, restore procedures and security headers.
