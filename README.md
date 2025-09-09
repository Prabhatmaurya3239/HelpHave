# HelpHave - Community Help Board

A Django-based community platform where users can post requests for help, offer services, chat with each other, manage transactions, and leave reviews. Built with Django backend and Bootstrap 5 frontend for a modern, responsive user experience.

## 🚀 Features

### Core Functionality
- **User Authentication**: Complete registration, login, and profile management system
- **Posts Management**: Create, edit, and browse help requests with image uploads
- **Real-time Chat**: Messaging system with live notifications and auto-refresh
- **Transaction System**: Manage service requests and track completion status
- **Reviews & Ratings**: Rate and review other users based on interactions
- **Dashboard**: Comprehensive statistics and user activity overview

### Technical Features
- **Responsive Design**: Bootstrap 5 with mobile-first approach
- **Image Upload**: Drag-and-drop image upload with preview functionality
- **Real-time Updates**: Auto-refreshing chat without page reload
- **Notifications**: Live chat notifications in navigation bar
- **Search & Filter**: Advanced search functionality for posts
- **Environmental Impact**: Carbon footprint tracking for posts

## 📁 Project Structure

\`\`\`
HelpHave/
├── community_help_board/          # Main Django project
│   ├── settings.py               # Project settings
│   ├── urls.py                   # Main URL configuration
│   └── wsgi.py                   # WSGI configuration
├── users/                        # User management app
│   ├── models.py                 # User profile models
│   ├── views.py                  # Authentication views
│   ├── forms.py                  # User forms
│   └── management/commands/      # Custom management commands
├── posts/                        # Posts management app
│   ├── models.py                 # Post and Category models
│   ├── views.py                  # Post CRUD operations
│   └── forms.py                  # Post creation forms
├── chat/                         # Chat messaging app
│   ├── models.py                 # Message models
│   ├── views.py                  # Chat functionality
│   └── forms.py                  # Message forms
├── transactions/                 # Transaction management app
│   ├── models.py                 # Transaction models
│   ├── views.py                  # Transaction handling
│   └── forms.py                  # Transaction forms
├── reviews/                      # Review system app
│   ├── models.py                 # Review models
│   ├── views.py                  # Review functionality
│   └── forms.py                  # Review forms
├── dashboard/                    # Dashboard app
│   ├── models.py                 # Dashboard models
│   └── views.py                  # Statistics views
├── templates/                    # HTML templates
│   ├── base.html                 # Base template
│   ├── users/                    # User templates
│   ├── posts/                    # Post templates
│   ├── chat/                     # Chat templates
│   ├── transactions/             # Transaction templates
│   ├── reviews/                  # Review templates
│   └── dashboard/                # Dashboard templates
├── media/                        # User uploaded files
│   └── posts/                    # Post images
├── static/                       # Static files (CSS, JS, images)
└── manage.py                     # Django management script
\`\`\`

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- Django 4.2+
- SQLite (default) or PostgreSQL/MySQL

### Setup Instructions

1. **Clone the repository**
   \`\`\`bash
   git clone <repository-url>
   cd HelpHave
   \`\`\`

2. **Create virtual environment**
   \`\`\`bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   \`\`\`

3. **Install dependencies**
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

4. **Configure database**
   \`\`\`bash
   python manage.py makemigrations
   python manage.py migrate
   \`\`\`

5. **Create superuser**
   \`\`\`bash
   python manage.py createsuperuser
   \`\`\`

6. **Load demo data (optional)**
   \`\`\`bash
   python manage.py loaddemo
   \`\`\`

7. **Run development server**
   \`\`\`bash
   python manage.py runserver
   # Or use custom command: python manage.py rundev
   \`\`\`

8. **Access the application**
   - Open browser to `http://127.0.0.1:8000`
   - Admin panel: `http://127.0.0.1:8000/admin`

## 🎯 Usage

### For Users
1. **Register/Login**: Create account or login to existing account
2. **Browse Posts**: View help requests from community members
3. **Create Posts**: Post your own help requests with images
4. **Chat**: Message other users directly through the platform
5. **Transactions**: Request services and track completion
6. **Reviews**: Rate and review other community members
7. **Dashboard**: View your activity statistics and history

### For Administrators
- Access admin panel to manage users, posts, and system settings
- Monitor community activity through dashboard
- Moderate content and user interactions

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:
\`\`\`env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3
MEDIA_ROOT=media/
STATIC_ROOT=static/
\`\`\`

### Database Configuration
- Default: SQLite (for development)
- Production: Configure PostgreSQL or MySQL in `settings.py`

### Media Files
- User uploads stored in `media/` directory
- Configure `MEDIA_ROOT` and `MEDIA_URL` in settings

## 🚀 Deployment

### Production Checklist
1. Set `DEBUG = False` in settings
2. Configure production database
3. Set up static file serving
4. Configure media file storage
5. Set proper `ALLOWED_HOSTS`
6. Use environment variables for sensitive data
7. Set up HTTPS and security headers

### Recommended Deployment Platforms
- **Heroku**: Easy deployment with PostgreSQL addon
- **DigitalOcean**: App Platform or Droplets
- **AWS**: EC2 with RDS database
- **Railway**: Simple Django deployment

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

- **Issues**: Report bugs or request features via GitHub Issues
- **Documentation**: Check the code comments and docstrings
- **Community**: Join our community discussions

## 🔄 Recent Updates

- ✅ Added real-time chat notifications
- ✅ Implemented image upload with preview
- ✅ Enhanced Bootstrap 5 UI/UX
- ✅ Added edit post functionality
- ✅ Improved responsive design
- ✅ Added environmental impact tracking

---

**Built with ❤️ using Django and Bootstrap 5**
