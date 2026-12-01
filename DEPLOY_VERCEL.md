# Deploy to Vercel (Django Student System)

## 1. One-time preparation
1. Your zip contained a virtual environment folder named `.env/` (about 110 MB). It must NOT be
   uploaded. It is already listed in `.gitignore` and `.vercelignore`. Rename it for next time:
   use `python -m venv venv` (a folder called `.env` also clashes with the `.env` settings file).
2. Push the project to GitHub (without `.env/`, `db.sqlite3`, `staticfiles/`).

## 2. Create a PostgreSQL database (required)
Vercel's filesystem is read-only, so SQLite does not work. Use a free database:
- Vercel dashboard -> Storage / Marketplace -> **Neon** (or Supabase), or neon.tech directly.
- Copy the connection string (`postgres://...`).

## 3. Import the project in Vercel
Vercel -> Add New -> Project -> choose your GitHub repo. Framework is detected as Django
(it finds `manage.py`). Do not change the build settings.
Add these **Environment Variables** (Production + Preview):

| Name | Value |
|------|-------|
| `SECRET_KEY` | long random string (`python -c "import secrets;print(secrets.token_urlsafe(50))"`) |
| `DATABASE_URL` | your Postgres URL (set automatically if you added the DB from Vercel) |
| `CLOUDINARY_URL` | *(optional)* `cloudinary://API_KEY:API_SECRET@CLOUD_NAME` for profile pictures |

`DEBUG` is automatically `False` on Vercel. `*.vercel.app` hosts and CSRF origins are already allowed.
For a custom domain add: `ALLOWED_HOSTS=yourdomain.com` and `CSRF_TRUSTED_ORIGINS=https://yourdomain.com`.

Click **Deploy**. Static files (`collectstatic`) are handled by Vercel automatically.

## 4. Create the tables and demo data (once, from your computer)
Vercel does not run migrations. Run them against the cloud database:

```bash
python -m venv venv
venv\Scripts\activate            # Windows   (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt

# Windows PowerShell:
$env:DATABASE_URL="postgres://...your url..."
# Mac/Linux:  export DATABASE_URL="postgres://...your url..."

python manage.py migrate
python manage.py setup_test_data --student-count 100 --admin-pass "A-Strong-Password"
```
Run `python manage.py migrate` again after every future model change.

## 5. Security note
The home page prints the demo logins (`admin / admin123456`, etc.). That is fine for a classroom demo,
but on a public URL anyone can log in to `/admin/`. For anything real: use a strong `--admin-pass`,
and remove the passwords from `templates/home.html` / `student_system/views.py`.

## Limits on Vercel
- Uploaded files cannot be saved to disk. Without `CLOUDINARY_URL`, profile pictures will not persist.
- Functions time out after 30 seconds (see `vercel.json`).
- Do not run migrations/seed code inside `wsgi.py` or `app.py` (it was removed on purpose).
