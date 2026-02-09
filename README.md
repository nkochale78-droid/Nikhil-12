
# ArtbyAnchal — Digital Art Showcase

A small starter project (Flask + HTML/CSS/JS) to run locally in VS Code.

## What is included
- Frontend: `templates/index.html` + `static/css/style.css` + `static/js/main.js`
- Backend: `app.py` (Flask) with a contact form that stores messages.
- Admin interface: `/admin` to view messages (default creds shown below).
- Optional MySQL support (configure via `.env`), otherwise it uses SQLite.

## Quick setup (Windows)
1. Install Python 3.10+ (if not present) and open the project folder in **VS Code**.
2. Open VS Code terminal (View → Terminal).
3. Create a virtual environment:
   ```
   python -m venv venv
   ```
4. Activate venv:
   ```
   venv\Scripts\activate
   ```
5. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
6. Copy `.env.example` to `.env` and edit if needed (set DB credentials for MySQL or leave blank to use SQLite).
7. Initialize DB (creates tables):
   ```
   python init_db.py
   ```
8. Run the app:
   ```
   python app.py
   ```
9. Open `http://127.0.0.1:5000` in your browser.

## Quick setup (macOS / Linux)
Same as above, but activate venv with:
```
source venv/bin/activate
```

## Default admin credentials
- Username: `anchal`
- Password: `anchal@12345`

**Change these in the `.env` file before deploying publicly.** Do not commit secrets to public repos.

## Notes & enhancements you can add
- Hook up the Instagram API to show latest posts.
- Add image gallery, upload flow, or integrate with cloud storage.
- Improve security: use hashed passwords, HTTPS, and environment-managed secrets for production.

Happy building! — If you want, I can also walk you through deploying this to a free hosting provider or adding image upload/gallery features.
