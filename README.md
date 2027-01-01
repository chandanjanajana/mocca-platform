<<<<<<< HEAD
# MOCCA – Learn, Shop and Grow

A Django starter platform containing eight service divisions:
Education, Store, Digital Products, Services, Community, Careers, Booking and Utilities.

## Important scope note

This is a working foundation/MVP, not a finished commercial marketplace. It includes:
- Django authentication and registration
- Membership plans and manual membership activation
- Vendor application and approval workflow
- Admin-managed product/course/service/job/tool content
- Public module pages and detail pages
- Community discussion posting
- Booking requests
- SQLite for local development and PostgreSQL configuration for deployment

Payment gateway, cart/checkout, shipping integration, seller payout automation, course purchase/enrolment checkout, email verification, advanced seller self-service and production moderation workflows are not yet implemented. Payment gateway integration is intentionally deferred as requested. Do not accept real payments using this starter.

## Windows / VS Code setup

1. Install Python 3.11 or newer and VS Code.
2. Extract the ZIP.
3. Open the extracted `MOCCA_Django_Project` folder in VS Code.
4. Open Terminal → New Terminal.
5. Create a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run:
   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
   and activate again.

6. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

7. Copy `.env.example` to `.env`. Change `SECRET_KEY` before deployment.
8. Create database tables:

   ```powershell
   python manage.py makemigrations portal
   python manage.py migrate
   ```

9. Create administrator:

   ```powershell
   python manage.py createsuperuser
   ```

10. Start the website:

   ```powershell
   python manage.py runserver
   ```

11. Open:
   - Website: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## Initial admin configuration

1. Sign in at `/admin/`.
2. Add Membership Plans (for example, monthly and annual).
3. Add categories.
4. Add courses, products, services, jobs and utility tools.
5. Set content status to Published where applicable.
6. Review seller applications under Vendor Profiles.
7. Review subscription requests under Subscriptions.
8. Verify payment outside the system while gateway integration is pending, then select the relevant subscription and use the admin action to activate it.

## Database

- Local: SQLite (`db.sqlite3`)
- Production: PostgreSQL via `DATABASE_URL`

Example production environment variables:

```text
DEBUG=False
SECRET_KEY=your-long-random-production-secret
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DBNAME
SECURE_SSL_REDIRECT=True
```

## Deployment notes

Use a managed PostgreSQL database and a persistent/private object-storage service for uploaded media. Configure environment variables in the hosting provider. Build command:

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
```

Start command:

```bash
gunicorn config.wsgi:application
```

Run migrations as a controlled release step. Back up the database and media. Set `ALLOWED_HOSTS`, HTTPS and production secrets correctly.

## Security and commercial launch checklist

Before public launch:
- Implement and test payment gateway order creation, server-side signature verification and webhook idempotency.
- Implement cart, checkout, order lifecycle, shipping, refunds and seller settlement ledger.
- Add role-based restrictions and seller-owned object checks for all create/edit/delete endpoints.
- Add email verification, password reset, rate limiting and MFA for administrators.
- Restrict digital file downloads to verified purchasers using private storage and expiring links.
- Add privacy policy, terms, seller agreement, refund policy and grievance process.
- Review Indian tax, marketplace and payment settlement requirements with qualified professionals.
- Test permissions, backups, restore, upload limits and security headers.

## Notes

The Django admin is the initial administrative interface. It is not a complete custom analytics dashboard. The membership activation action is a manual development workflow, not a payment confirmation mechanism.
=======
# mocca-platform
>>>>>>> cbca4664858c4673354c965d5095253071d9b844
