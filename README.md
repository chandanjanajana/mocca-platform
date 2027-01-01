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

## Deploy on Render

1. Push this repository to GitHub.
2. Sign in to Render and choose **New → Blueprint**.
3. Connect the GitHub repository and select the branch containing this deployment configuration.
4. Render reads `render.yaml` and provisions the Django web service and PostgreSQL database.
5. Review the services and estimated charges, then approve creation.
6. Wait for the first deployment to finish. Open the generated `onrender.com` URL.
7. Open the web service's **Shell** and create the first administrator:

   ```bash
   python manage.py createsuperuser
   ```

8. Sign in at `/admin/` and create categories, membership plans and marketplace listings.

The blueprint sets `DEBUG=False`, generates a Django `SECRET_KEY`, connects PostgreSQL, collects static files and applies migrations during the build. Keep the secret key private. Do not commit production credentials to GitHub.

### Custom domain

After the Render service is live, add the domain in **Settings → Custom Domains** in Render. Follow the exact DNS records Render displays at your domain registrar. Render provisions HTTPS after DNS verification. A domain purchase and DNS access are required; the repository cannot configure those on your behalf.

### Uploaded files

The current Django media configuration writes uploads to the service filesystem. Render service filesystems are ephemeral, so product images and digital files can be lost during redeploys or restarts. Before accepting seller uploads or paid digital products, connect persistent object storage (for example, an S3-compatible service) and configure private access for purchaser-only downloads.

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
