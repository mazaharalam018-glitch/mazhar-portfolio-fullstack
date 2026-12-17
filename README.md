# Mazhar Alam — Full Stack Developer Portfolio

Premium React + Tailwind portfolio with a Django REST API and PostgreSQL-ready backend. Your profile photos, About photo, project cover images and portfolio text are managed from Django Admin. Contact form submissions are stored in the database and appear in the admin inbox.

## Features
- React + Vite + Tailwind CSS v4
- Smooth section navigation (Home, About, Skills, Projects, Services, Contact)
- Motion animations, subtle 3D hover tilt, animated grid background, glass panels
- Project cards loaded from Django API with fallback seed projects
- Django REST Framework API, Django Admin project CRUD, image uploads
- PostgreSQL configuration via environment variables (SQLite fallback for local quick start)
- Education/experience timeline intentionally omitted

## Run locally
### Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate | macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env # Windows; on macOS/Linux: cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_projects
python manage.py runserver
```
API: `http://127.0.0.1:8000/api/projects/` | Admin: `http://127.0.0.1:8000/admin/`

### Frontend
```bash
cd frontend
npm install
copy .env.example .env # Windows; macOS/Linux: cp .env.example .env
npm run dev
```
Frontend defaults to `http://127.0.0.1:8000/api`.

## Upload/manage projects
Log into Django Admin, open **Projects**, and add/edit items. Upload a cover image, add the deployed URL and GitHub URL, select featured, and set display order. The public API returns published projects only.

## Deployment checklist
- Use PostgreSQL and set `DATABASE_URL` (or individual DB vars)
- Set `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`
- Configure HTTPS, static files (WhiteNoise), media storage (cloud storage recommended), and email for contact notifications if desired
- Backend endpoint is public read-only for projects; admin uses Django auth
