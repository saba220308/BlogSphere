# BlogSphere – Blog Platform with Comments

**Share Your Stories. Inspire the World.**

BlogSphere is a full-stack blogging platform developed using Python Flask, HTML, CSS, JavaScript, and SQLite. It allows users to register, log in, publish blog posts, manage their articles, and interact with other users through comments.

## Features

- User registration and login authentication
- Secure password hashing
- User dashboard
- Create, edit, and delete blog posts
- Categorize blog posts
- Individual blog article pages
- Add and delete comments
- User-based content ownership
- SQLite database integration
- Responsive premium dark-themed interface

## Technologies Used

| Technology | Purpose |
|---|---|
| HTML5 | Website structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| Python | Backend programming |
| Flask | Web framework |
| SQLite | Database management |
| Werkzeug | Password hashing |

## Project Structure

```text
BlogSphere/
│
├── app.py
├── database.py
├── requirements.txt
├── blogsphere.db
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── post_form.html
│   └── post_details.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd BlogSphere
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Initialize the database

```bash
python database.py
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in browser

```text
http://127.0.0.1:5000
```

## Application Modules

1. **Authentication Module** – User registration, login, logout, and session management.
2. **Blog Management Module** – Create, view, edit, and delete blog posts.
3. **Comment Module** – Add, display, and delete comments.
4. **Dashboard Module** – Manage personal blog posts.
5. **Database Module** – Store and manage users, posts, and comments.

## Future Enhancements

- RESTful API integration
- Search and filter functionality
- Blog likes and bookmarks
- User profile management
- Image uploads for blog posts
- Pagination

## Project Information

**Project Name:** BlogSphere  
**Project Type:** Full-Stack Web Development  
**Frontend:** HTML, CSS, JavaScript  
**Backend:** Python Flask  
**Database:** SQLite  

## Author

**Sabarish S.**

GitHub: [saba220308](https://github.com/saba220308)

---

*BlogSphere – Share Your Stories. Inspire the World.*
