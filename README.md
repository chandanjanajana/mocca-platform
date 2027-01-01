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
- Responsive marketplace homepage and navigation
- Render deployment blueprint with managed PostgreSQL

## Free Render deployment (testing/demo)

1. Push this repository to GitHub.
2. Sign in to Render and choose **New → Blueprint**.
3. Connect `chandanjanajana/mocca-platform` and select `main`.
4. Render reads `render.yaml`. Confirm the web service plan is **Free** before creating it.
5. Wait for deployment and open the generated `onrender.com` URL.

The free blueprint deploys the Django web service only. It uses SQLite because no permanent database is provisioned. Render's free web service sleeps after 15 minutes without traffic and its local filesystem is ephemeral. This means SQLite data, uploaded files and administrator-created listings can disappear after a restart, spin-down or redeploy. Use this setup only for a temporary demonstration; do not enter real customer data.

To create the first administrator, use a one-off local environment with the same code and a persistent database, or temporarily use an eligible paid service with Shell access. The Render Free web service does not provide Dashboard Shell access.

### Permanent data at no cost

For a longer-running free experiment, connect a separate free database provider and external object storage, after checking their current limits and terms. This is not provisioned by the Render-only free blueprint. Keep regular exports and backups; free-tier services can change or suspend usage.

### Custom domain

A free Render web service can use its generated `onrender.com` address. A custom domain requires owning the domain; follow the DNS records Render shows under **Settings → Custom Domains**. HTTPS is provisioned after DNS verification.

### Uploaded files

Do not rely on the Render service filesystem for product images or digital files. Use external object storage before accepting seller uploads or paid digital products.

## Local development

Install Python 3.11 or newer:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Website: http://127.0.0.1:8000/  
Admin: http://127.0.0.1:8000/admin/

## MVP limitations

This repository is not yet a complete commercial marketplace. Cart and checkout, payment gateway integration, shipping, refunds, seller payouts, paid course enrolment and purchaser-only digital downloads are not implemented. Do not accept real payments until these workflows, security controls and applicable Indian compliance requirements have been implemented and tested.
