# Samreddhe Singh – Consultation Website

A responsive Flask website with a consultation enquiry form and an admin dashboard.

## Features
- Home, About, Services and Contact pages
- Astrology, Numerology, Residential Vastu, Commercial Vastu and Industrial Vastu service sections
- WhatsApp and click-to-call links
- Enquiry form stored in the database
- Admin login and enquiry status management
- Admin service visibility and testimonial management
- SQLite by default; optional MySQL connection
- CSRF protection on forms

## 1. Run on Windows (PowerShell)

Open PowerShell inside this project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python run.py
```

Open: http://127.0.0.1:5000

If PowerShell blocks activation, run this once in the same terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

SQLite database is created automatically in `instance/samreddhe.db`.

## 2. Admin panel

Open: http://127.0.0.1:5000/admin/login

Default local credentials:
- Username: `admin`
- Password: `ChangeMe123!`

Change `ADMIN_PASSWORD` and `SECRET_KEY` in `.env` before deployment. The first admin user is created from these environment values on first login. If you change the environment password after the admin user has already been created, update the existing admin password in the database or reset the local database.

## 3. Optional MySQL Workbench setup

1. Open MySQL Workbench and connect to your local MySQL server.
2. Run:

```sql
CREATE DATABASE samreddhe_website
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

3. In `.env`, set:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_MYSQL_PASSWORD@localhost/samreddhe_website?charset=utf8mb4
```

4. Restart Flask. Tables will be created automatically.

Do not upload your `.env` file or database credentials to GitHub.

## 4. Before publishing the website

- Replace the portrait placeholders with Samreddhe's approved, high-resolution photographs.
- Confirm the exact business name styling, consultation process, service descriptions and preferred contact details with her.
- Add only genuine testimonials after obtaining client permission.
- Confirm whether online/in-person consultations are available and add hours, pricing and booking slots only after approval.
- Add a domain, production hosting, HTTPS and production database.
- Set `debug=False` in production and use a production WSGI server such as Waitress or Gunicorn.
- Add database backups and a privacy policy before collecting real customer enquiries.

## Content accuracy note

The Instagram screenshot supplied for this project shows:
- Name: Samreddhe Singh
- Handle: @smredhi9
- Roles: Astrologer, Numerologist, Vastu Expert
- Location: Dwarka, Delhi, India 110075
- Phone: +91 98734 66205
- Bio claim: 500+ happy clients

A public Pinnacle Vastu profile also describes residential, commercial and industrial Vastu and numerology consultation. Some public directory details differ from the Instagram screenshot, so this project uses the Instagram phone number. No unverified qualifications, awards, prices, guarantees or client testimonials have been added.

## Main folders

- `app/routes.py` – website routes and backend form/admin logic
- `app/models.py` – database tables
- `app/templates/` – HTML pages
- `app/static/css/style.css` – responsive styling
- `app/static/js/main.js` – small frontend behavior
- `run.py` – application entry point
