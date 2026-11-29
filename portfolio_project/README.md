# Atharva Gurav — Portfolio (Django, MVT)

A full Django portfolio site: admin-managed projects, a live availability-driven
contact/meeting form, and an animated UI (rotating background + floating shapes).

## Apps (MVT, multiple apps)

- **core** — Home / About / Connect pages, plus `SiteProfile` (your name, bio,
  tagline, email, phone, GitHub, LinkedIn, Twitter, profile photo, resume),
  `Skill` and `EducationEntry` — all editable from `/admin/`.
- **projects** — the `Project` model (name, URL, description, tech stack,
  thumbnail, featured flag) and the public Projects page. Add/edit projects
  from `/admin/` any time — no code changes needed.
- **meetings** — `Availability` (your free/busy time per day of the week) and
  `MeetingRequest` (messages submitted through the Contact / Fix a Meeting
  form). The contact page always shows your *current* admin-set availability.

## 1. Local setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate        # creates db.sqlite3 and seeds your profile,
                                 # skills, education, availability (Mon-Fri
                                 # 7-8 PM) and one placeholder project
python manage.py createsuperuser

python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the site and `http://127.0.0.1:8000/admin/`
to log in and edit everything (your bio, skills, education, projects,
availability, and view meeting requests people send you).

## 2. First things to do in `/admin/`

1. **Site Profile** → update bio, upload a profile photo and (optionally) a
   resume PDF.
2. **Projects** → delete the placeholder "My GitHub Projects" entry and add
   your real projects (name, URL, description, tech stack, thumbnail).
3. **Availability** → confirm/adjust your weekly free time (seeded as
   Mon–Fri, 7–8 PM; Sat/Sun off).
4. **Meeting Requests** → this is where messages from your Contact page land.

## 3. Adding background images (optional)

The rotating background works out of the box with animated gradients. To use
real photos, just drop three images into `static/images/` named:

```
static/images/bg1.jpg
static/images/bg2.jpg
static/images/bg3.jpg
```

The CSS (`static/css/style.css`, `.bg-layer--1/2/3`) already references these
paths and will crossfade between them automatically — no other changes needed.

## 4. Deployment checklist

Before going live:

- [ ] Set real environment variables (don't commit secrets):
      `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`,
      `DJANGO_ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com`
- [ ] `python manage.py collectstatic` (Whitenoise serves static files in
      production — already wired up in `settings.py` and `MIDDLEWARE`)
- [ ] Run with gunicorn: `gunicorn portfolio.wsgi:application`
- [ ] For a platform like Render / Railway / PythonAnywhere: point the start
      command at the gunicorn line above, and set the env vars from above in
      their dashboard.
- [ ] SQLite is fine for a personal portfolio with light traffic; swap
      `DATABASES` in `settings.py` for Postgres if you outgrow it.
- [ ] Make sure `media/` (profile photo, resume, project thumbnails) is on
      persistent storage on your host, or move to something like Cloudinary/S3
      if your host wipes the filesystem on redeploy.

## 5. Project structure

```
portfolio_project/
├── manage.py
├── requirements.txt
├── portfolio/            # settings, root urls, wsgi/asgi
├── core/                 # SiteProfile, Skill, EducationEntry + Home/About/Connect
├── projects/             # Project model + Projects page
├── meetings/             # Availability + MeetingRequest + Contact page
├── templates/            # base.html + per-app templates
└── static/
    ├── css/style.css     # theme, animations, bg rotation, floating shapes
    ├── js/main.js
    └── images/           # drop bg1.jpg/bg2.jpg/bg3.jpg here (optional)
```
