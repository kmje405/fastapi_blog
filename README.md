# FastAPI Blog for Code In Place 2026 through Stanford University.

A modern, full-featured blog application built with FastAPI, featuring user
authentication, post management, and a responsive web interface.

## Features

### 🔐 Authentication & User Management

- User registration and login with JWT tokens
- Secure password hashing using Argon2
- Profile picture upload and management
- User profile management

### 📝 Blog Functionality

- Create, read, update, and delete blog posts
- Pagination support for post listings
- User-specific post views
- Rich text content support

### 🎨 Frontend

- Responsive web interface with modern CSS
- Progressive Web App (PWA) support
- Interactive JavaScript for dynamic content
- Mobile-friendly design

### 🛠️ Technical Features

- Async/await support throughout
- SQLAlchemy ORM with async support
- Pydantic data validation
- Image processing with Pillow
- RESTful API design
- Comprehensive error handling

## Tech Stack

- **Backend**: FastAPI, Python 3.13+
- **Database**: SQLite with SQLAlchemy (async)
- **Authentication**: JWT with pwdlib (Argon2)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Image Processing**: Pillow
- **Validation**: Pydantic
- **Package Management**: uv

## Project Structure

```
fastapi_blog/
├── main.py                 # FastAPI application entry point
├── config.py              # Application configuration
├── database.py            # Database setup and session management
├── models.py              # SQLAlchemy database models
├── schemas.py             # Pydantic schemas for API validation
├── auth.py                # Authentication utilities
├── image_utils.py         # Image processing utilities
├── populate_db.py         # Database seeding script
├── routers/               # API route modules
│   ├── __init__.py
│   ├── users.py          # User management endpoints
│   └── posts.py          # Blog post endpoints
├── templates/             # Jinja2 HTML templates
│   ├── layout.html       # Base template
│   ├── home.html         # Homepage
│   ├── post.html         # Individual post view
│   ├── user_posts.html   # User's posts
│   ├── login.html        # Login form
│   ├── register.html     # Registration form
│   ├── account.html      # Account management
│   └── error.html        # Error pages
├── static/               # Static assets
│   ├── css/
│   │   └── main.css      # Main stylesheet
│   ├── js/
│   │   ├── auth.js       # Authentication JavaScript
│   │   └── utils.js      # Utility functions
│   ├── icons/            # PWA icons and favicon
│   ├── profile_pics/     # Default profile pictures
│   └── site.webmanifest  # PWA manifest
├── media/                # User uploads
│   └── profile_pics/     # User profile pictures
├── pyproject.toml        # Project configuration
├── uv.lock              # Dependency lock file
└── .gitignore           # Git ignore rules
```

## Installation

### Prerequisites

- Python 3.13 or higher
- [uv](https://github.com/astral-sh/uv) package manager

### Setup

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd fastapi_blog
   ```

2. **Install dependencies**

   ```bash
   uv sync
   ```

3. **Create environment file**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and set your secret key:

   ```env
   SECRET_KEY=your-secret-key-here
   ```

   Generate a secure secret key:

   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(32))"
   ```

4. **Initialize the database** (optional - will be created automatically)

   ```bash
   uv run python populate_db.py
   ```

5. **Run the application**
   ```bash
   uv run fastapi dev main.py
   ```

The application will be available at `http://localhost:8000`

## API Documentation

Once running, visit:

- **Interactive API docs**: `http://localhost:8000/docs`
- **ReDoc documentation**: `http://localhost:8000/redoc`

### Key API Endpoints

#### Authentication

- `POST /api/users` - Register new user
- `POST /api/users/token` - Login and get access token
- `GET /api/users/me` - Get current user profile
- `PUT /api/users/me` - Update user profile
- `POST /api/users/me/profile-picture` - Upload profile picture

#### Posts

- `GET /api/posts` - List posts with pagination
- `POST /api/posts` - Create new post (authenticated)
- `GET /api/posts/{post_id}` - Get specific post
- `PUT /api/posts/{post_id}` - Update post (owner only)
- `DELETE /api/posts/{post_id}` - Delete post (owner only)
- `GET /api/posts/users/{user_id}` - Get posts by specific user

## Web Interface

The application provides a full web interface accessible through:

- **Homepage** (`/`) - Browse all blog posts
- **Post View** (`/posts/{id}`) - Read individual posts
- **User Posts** (`/users/{id}/posts`) - View posts by specific user
- **Login** (`/login`) - User authentication
- **Register** (`/register`) - New user registration
- **Account** (`/account`) - Profile management

## Configuration

The application uses Pydantic Settings for configuration management. Key
settings:

- `SECRET_KEY`: JWT signing secret (required)
- `ALGORITHM`: JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration (default: 30)
- `MAX_UPLOAD_SIZE_BYTES`: Max file upload size (default: 5MB)
- `POSTS_PER_PAGE`: Pagination size (default: 10)

## Development

### Database Management

The application uses SQLite by default. The database file will be created
automatically when you first run the app.

To populate with sample data:

```bash
uv run python populate_db.py
```

### Image Processing

Profile pictures are automatically:

- Resized to 150x150 pixels
- Converted to JPEG format
- Stored in `media/profile_pics/`
- Given unique filenames to prevent conflicts

### Code Quality

The project includes development dependencies for code quality:

- **MyPy**: Static type checking
- **Python LSP Server**: Language server support

## Deployment

### Environment Variables

For production deployment, ensure these environment variables are set:

- `SECRET_KEY`: Strong, unique secret key
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Appropriate token lifetime
- `MAX_UPLOAD_SIZE_BYTES`: File upload limits

### Database

For production, consider migrating to PostgreSQL:

1. Update dependencies in `pyproject.toml`
2. Modify database URL in `database.py`
3. Update connection settings

### Static Files

In production, serve static files through a reverse proxy (nginx) or CDN for
better performance.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for
details.

## Security

- Passwords are hashed using Argon2
- JWT tokens for stateless authentication
- File upload validation and size limits
- SQL injection protection via SQLAlchemy ORM
- XSS protection through template escaping

---

Built with ❤️ using FastAPI and modern Python practices. This project was my
final project for Code in Place 2026 through Stanford University. This point of
this project was to learn more about backend web development with Python and I
followed a wonderful tutorial by Corey Shafer. It's available on youtube and
totally worth the effort.
