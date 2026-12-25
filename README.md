# AI Real Estate CRM

A modern web application combining **Vue.js frontend** and **Django backend** to build an AI-powered Customer Relationship Management system for real estate businesses.

## 🚀 Features

- **AI-Powered Agent**: Intelligent agent for property recommendations and customer interactions
- **User Authentication**: Secure login and registration system
- **Property Management**: Browse, search, and manage real estate properties
- **Buyer Management**: Track and manage buyer information and preferences
- **Responsive UI**: Modern Vue.js interface with real-time updates
- **REST API**: Django REST Framework backend for scalable operations

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** - [Download](https://www.python.org/downloads/)
- **Node.js 16+** - [Download](https://nodejs.org/)
- **Git** - [Download](https://git-scm.com/)
- **pip** - Python package manager (comes with Python)
- **npm** or **yarn** - Node.js package manager

## 🛠️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/codeartisanlab/ai-realestate-crm.git
cd ai-realestate-crm
```

### 2. Backend Setup (Django)

#### 2.1 Create Virtual Environment

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv env

# Activate virtual environment
# On macOS/Linux:
source env/bin/activate

# On Windows:
env\Scripts\activate
```

#### 2.2 Install Dependencies

```bash
pip install -r requirements.txt
```

#### 2.3 Database Migrations

```bash
python manage.py migrate
```

#### 2.4 Load Demo Data (Optional)

```bash
python seed_demo.py
```

#### 2.5 Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

#### 2.6 Run Development Server

```bash
python manage.py runserver
```

The backend API will be available at: `http://localhost:8000`

**Admin Panel**: `http://localhost:8000/admin`

### 3. Frontend Setup (Vue.js)

#### 3.1 Install Dependencies

```bash
# Navigate to frontend directory
cd ../frontend

# Install dependencies using npm
npm install

# Or using yarn
yarn install
```

#### 3.2 Configure API Endpoint

Update the API base URL in `src/api.ts` if needed:

```typescript
const API_BASE_URL = 'http://localhost:8000/api';
```

#### 3.3 Run Development Server

```bash
# Using npm
npm run dev

# Or using yarn
yarn dev
```

The frontend will be available at: `http://localhost:5173`

## 📂 Project Structure

```
ai-realestate-crm/
├── backend/
│   ├── config/              # Django project settings
│   │   ├── settings.py     # Main settings
│   │   ├── urls.py         # URL routing
│   │   ├── wsgi.py         # WSGI configuration
│   │   └── asgi.py         # ASGI configuration
│   ├── crm/                 # Main CRM app
│   │   ├── models.py       # Database models
│   │   ├── views.py        # API views
│   │   ├── serializers.py  # DRF serializers
│   │   ├── ai_utils.py     # AI utilities
│   │   └── migrations/     # Database migrations
│   ├── manage.py            # Django CLI
│   ├── requirements.txt     # Python dependencies
│   └── seed_demo.py         # Demo data script
│
├── frontend/
│   ├── src/
│   │   ├── components/     # Vue components
│   │   ├── views/          # Page views
│   │   │   ├── HomeView.vue      # Home page
│   │   │   ├── AuthView.vue      # Login/Register
│   │   │   ├── BuyerView.vue     # Buyer management
│   │   │   └── AgentView.vue     # AI Agent interface
│   │   ├── router/         # Vue Router configuration
│   │   ├── assets/         # Static assets
│   │   ├── App.vue         # Root component
│   │   ├── main.js         # Entry point
│   │   ├── api.ts          # API client
│   │   └── style.css       # Global styles
│   ├── public/             # Public static files
│   ├── index.html          # HTML template
│   ├── package.json        # NPM dependencies
│   ├── vite.config.js      # Vite configuration
│   └── README.md           # Frontend README
│
└── .gitignore              # Git ignore rules
```

## 🔗 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout

### Properties
- `GET /api/properties/` - List all properties
- `GET /api/properties/{id}/` - Get property details
- `POST /api/properties/` - Create property (Admin)
- `PUT /api/properties/{id}/` - Update property (Admin)
- `DELETE /api/properties/{id}/` - Delete property (Admin)

### Buyers
- `GET /api/buyers/` - List all buyers
- `GET /api/buyers/{id}/` - Get buyer details
- `POST /api/buyers/` - Create buyer
- `PUT /api/buyers/{id}/` - Update buyer

### AI Agent
- `POST /api/agent/recommend/` - Get property recommendations
- `POST /api/agent/chat/` - Chat with AI agent

## 🔧 Build & Deployment

### Frontend Build

```bash
cd frontend
npm run build
```

This creates a `dist/` folder with optimized production files.

### Backend Deployment

For production deployment:

```bash
# Collect static files
python manage.py collectstatic

# Run with production server (e.g., Gunicorn)
gunicorn config.wsgi:application
```

## 📝 Environment Variables

Create `.env` files in both backend and frontend directories:

### Backend (.env)

```
DEBUG=False
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://user:password@localhost:5432/crm_db
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Frontend (.env)

```
VITE_API_BASE_URL=http://localhost:8000/api
```

## 🧪 Testing

### Backend Tests

```bash
cd backend
python manage.py test
```

### Frontend Tests

```bash
cd frontend
npm run test
```

## 🐛 Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```bash
python manage.py runserver 8080
```

**Database errors:**
```bash
# Reset migrations (development only)
python manage.py migrate crm zero
python manage.py migrate
```

**Missing dependencies:**
```bash
pip install --upgrade -r requirements.txt
```

### Frontend Issues

**Port 5173 already in use:**
```bash
npm run dev -- --port 3000
```

**Module not found errors:**
```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

## 📚 Documentation

- [Django Documentation](https://docs.djangoproject.com/)
- [Vue.js Documentation](https://vuejs.org/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Vite Documentation](https://vitejs.dev/)

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🎯 Roadmap

- [ ] Advanced AI recommendations
- [ ] Real-time notifications
- [ ] Property image gallery
- [ ] Mobile app (React Native)
- [ ] Property price predictions
- [ ] Integration with real estate APIs
- [ ] User analytics dashboard
- [ ] Email notifications

## 📧 Support

For support, please open an issue on [GitHub](https://github.com/codeartisanlab/ai-realestate-crm/issues).

## 🙏 Acknowledgments

- Vue.js community
- Django community
- OpenAI for AI capabilities
- All contributors

---

**Happy Coding!** 🚀

If you found this project helpful, please consider giving it a ⭐ on GitHub!
