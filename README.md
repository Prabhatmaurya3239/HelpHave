<div align="center">

# 🤝 HelpHave — Community Help & Circular Sharing Platform

**A full-stack Django web application for hyper-local resource sharing, mutual aid, real-time coordination, and measurable sustainability impact.**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-helphave.onrender.com-0d9488?style=for-the-badge&logo=render&logoColor=white)](https://helphave.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-4.2.7-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Production-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)](https://getbootstrap.com/)

🔗 **Live Application:** [https://helphave.onrender.com](https://helphave.onrender.com) &nbsp;|&nbsp; 🩺 **Health Endpoint:** [https://helphave.onrender.com/healthz/](https://helphave.onrender.com/healthz/)

</div>

---

## 📌 Overview

**HelpHave** enables neighbors and campus communities to lend tools, borrow items, buy/sell essentials, report lost & found belongings, and share local announcements in one unified platform. Beyond listings, it manages the full peer-to-peer exchange lifecycle—from request and live messaging to completion, mutual reviews, and estimated **CO₂ emissions saved (~2 kg per completed exchange)**.

---

## ✨ Core Features

- **Multi-Type Community Feed:** Supports 7 post categories (`Lend`, `Borrow Request`, `Sell`, `Request`, `Lost Item`, `Found Item`, and `News/Announcement`) with multi-image galleries, keyword/location search, quick filter pills, and query-preserving pagination.
- **End-to-End Transaction Lifecycle:** Stateful request workflow (`Pending → Accepted → Completed / Cancelled`) with role-aware views for owners and requesters, duplicate-request protection, and automatic post status updates.
- **Live Post Messaging & Notifications:** Scoped discussion threads between post owners and requesters featuring AJAX incremental message polling, unread badges, and a navbar notification dropdown.
- **Trust & Reputation System:** Post-completion 5-star review system with interactive star selection, rating distribution breakdowns, and public member profile pages.
- **Personal Analytics Dashboard:** Real-time summary of active posts, pending incoming requests, completed exchanges, trust score, and cumulative environmental impact (`CO₂ saved`).
- **Modern UI/UX:** Custom emerald-teal & indigo design system over Bootstrap 5.3 with custom duotone SVG icons, drag-and-drop multi-image uploader, and responsive mobile-first layouts.

---

## 🏗️ Engineering Highlights

- **Modular 6-App Architecture:** Clean separation of concerns across `users`, `posts`, `transactions`, `chat`, `reviews`, and `dashboard`.
- **Production-Ready Configuration:** Environment-driven settings (`SECRET_KEY`, `DEBUG`, `RENDER_EXTERNAL_HOSTNAME`, `CSRF_TRUSTED_ORIGINS`), automatic PostgreSQL binding via `dj-database-url` with SQLite fallback for local development, and compressed static asset serving via **WhiteNoise** + **Gunicorn**.
- **Security & Reliability:** CSRF protection across all mutations, XSS-safe DOM rendering in live chat and notification scripts, owner-only authorization checks on post edits/deletes/acceptances, and `/healthz/` readiness endpoint for zero-downtime health checks.
- **Automated Test Coverage:** Integration tests covering health checks, filtering, CRUD workflows, transaction state transitions, chat notification triggers, and review creation.

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Backend** | Python 3.12, Django 4.2.7 |
| **Frontend** | HTML5, CSS3 (Custom Design System), Bootstrap 5.3, Vanilla JS (Fetch API), Custom SVG Icons |
| **Database** | PostgreSQL (Production on Render), SQLite (Local Development) |
| **Media & Assets** | Pillow (image processing), WhiteNoise (static file compression & serving) |
| **Deployment** | Render (`render.yaml` Blueprint), Gunicorn WSGI Server |

---

## 📁 Project Structure

```text
HelpHave/
├── community_help_board/   # Project settings, root URL routing (/healthz/), WSGI & compatibility layer
├── users/                  # Custom AbstractUser model, authentication, public/private profiles
├── posts/                  # Categories, multi-image posts, search/filtering & integration tests
├── transactions/           # Peer-to-peer request & exchange state management
├── chat/                   # Post-scoped messaging, polling APIs & unread notifications
├── reviews/                # Mutual 5-star ratings, comment history & rating breakdown analytics
├── dashboard/              # User KPIs, recent activity & CO₂ impact calculations
├── templates/              # Responsive Django templates across all modules
├── static/                 # Custom CSS variables/components, brand logo, hero artwork & JS
├── build.sh                # Production build script (deps, collectstatic, migrations)
├── render.yaml             # Render Infrastructure-as-Code Blueprint (Web Service + PostgreSQL)
├── Procfile                # Gunicorn process definition
└── requirements.txt        # Pinned Python dependencies
```

---

## 💻 Local Setup & Testing

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd HelpHave

# 2. Create and activate a virtual environment
python -m venv venv
# Windows (PowerShell): .\venv\Scripts\Activate.ps1
# macOS / Linux:        source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run database migrations & start the server
python manage.py migrate
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** locally, or run the test suite:

```bash
python manage.py test posts -v 2
```

---

## 🚀 Deployment Architecture (Render)

Live at **[https://helphave.onrender.com](https://helphave.onrender.com)** using Render Blueprint (`render.yaml`):

- **Build Command:** `./build.sh` (`pip install -r requirements.txt`, `collectstatic --no-input`, `migrate --noinput`)
- **Start Command:** `gunicorn community_help_board.wsgi:application`
- **Health Check:** `/healthz/`
- **Environment Variables:** `SECRET_KEY`, `DEBUG=False`, `DATABASE_URL`, `PYTHON_VERSION=3.12.7`
