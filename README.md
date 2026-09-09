# 🤝 HelpHave — Community Help Board

A dynamic, Django-based community platform where users can post requests for help, offer services, communicate in real-time, manage transactions, and leave reviews. Built with a robust backend and a modern, responsive frontend to facilitate seamless peer-to-peer assistance.

### 🛠️ Tech Stack

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Django](https://img.shields.io/badge/django-%23092E20.svg?style=for-the-badge&logo=django&logoColor=white)
![JavaScript](https://img.shields.io/badge/javascript-%23323330.svg?style=for-the-badge&logo=javascript&logoColor=%23F7DF1E)
![Bootstrap](https://img.shields.io/badge/bootstrap-%238511FA.svg?style=for-the-badge&logo=bootstrap&logoColor=white)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)

---

## 🚀 Key Features

### 🔹 Core Functionality
- **User Authentication:** Secure registration, login, and comprehensive profile management.
- **Post Management:** Create, edit, and browse help requests with drag-and-drop image uploads.
- **Real-Time Chat:** Messaging system featuring live notifications and seamless auto-refresh.
- **Transaction System:** Effortlessly manage service requests and track their completion status.
- **Reviews & Ratings:** Community trust building via user-to-user reviews based on interactions.
- **Analytics Dashboard:** Comprehensive statistics and overview of user activity.

### 🔹 Technical Highlights
- **Responsive UI/UX:** Mobile-first design implemented using Bootstrap 5.
- **Dynamic Media Handling:** Image upload with instant preview functionality.
- **Live Updates:** Auto-refreshing chat interface without requiring page reloads.
- **Advanced Filtering:** Powerful search and filter functionality for community posts.
- **Eco-Tracking:** Unique carbon footprint tracking for community activities.

---

## 📁 Project Architecture

```text
HelpHave/
├── community_help_board/    # Main Django project settings & routing
├── users/                   # Authentication & user profile models
├── posts/                   # Help requests & category management
├── chat/                    # Real-time messaging functionality
├── transactions/            # Service request & status handling
├── reviews/                 # Rating & review system
├── dashboard/               # Analytics & statistics views
├── templates/               # Modular HTML/Bootstrap templates
├── media/                   # User-uploaded files & images
└── static/                  # CSS, JS, and static assets
