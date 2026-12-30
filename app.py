
from flask import (
    Flask, render_template, request,
    redirect, url_for, session, flash
)
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from database import init_db, get_db_connection

app = Flask(__name__)

app.config["SECRET_KEY"] = "blogsphere-development-secret-change-this"


# ==============================
# LOGIN REQUIRED
# ==============================

def login_required(route_function):
    @wraps(route_function)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please login to continue.", "error")
            return redirect(url_for("login"))

        return route_function(*args, **kwargs)

    return wrapper


# ==============================
# HOME PAGE
# ==============================

@app.route("/")
def home():

    conn = get_db_connection()

    posts = conn.execute("""
        SELECT posts.*, users.username
        FROM posts
        JOIN users ON posts.user_id = users.id
        ORDER BY posts.created_at DESC
    """).fetchall()

    conn.close()

    return render_template("index.html", posts=posts)


# ==============================
# REGISTER
# ==============================

@app.route("/register", methods=["GET", "POST"])
def register():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not username or not email or not password:
            flash("All fields are required.", "error")
            return render_template("register.html")

        if len(username) < 3:
            flash("Username must contain at least 3 characters.", "error")
            return render_template("register.html")

        if len(password) < 8:
            flash("Password must contain at least 8 characters.", "error")
            return render_template("register.html")

        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return render_template("register.html")

        conn = get_db_connection()

        try:
            hashed_password = generate_password_hash(password)

            conn.execute("""
                INSERT INTO users (username, email, password)
                VALUES (?, ?, ?)
            """, (username, email, hashed_password))

            conn.commit()

            flash("Registration successful! Please login.", "success")
            return redirect(url_for("login"))

        except Exception:
            conn.rollback()
            flash("Username or email already exists.", "error")

        finally:
            conn.close()

    return render_template("register.html")


# ==============================
# LOGIN
# ==============================

@app.route("/login", methods=["GET", "POST"])
def login():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        conn = get_db_connection()

        user = conn.execute("""
            SELECT * FROM users WHERE email = ?
        """, (email,)).fetchone()

        conn.close()

        if user and check_password_hash(user["password"], password):

            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]

            flash("Welcome back to BlogSphere!", "success")
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "error")

    return render_template("login.html")


# ==============================
# DASHBOARD
# ==============================

@app.route("/dashboard")
@login_required
def dashboard():

    conn = get_db_connection()

    posts = conn.execute("""
        SELECT * FROM posts
        WHERE user_id = ?
        ORDER BY created_at DESC
    """, (session["user_id"],)).fetchall()

    conn.close()

    return render_template("dashboard.html", posts=posts)


# ==============================
# CREATE BLOG POST
# ==============================

@app.route("/create-post", methods=["GET", "POST"])
@login_required
def create_post():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            flash("Title and content are required.", "error")
            return render_template("post_form.html", post=None)

        if len(title) > 200:
            flash("Title cannot exceed 200 characters.", "error")
            return render_template("post_form.html", post=None)

        if not category:
            category = "General"

        conn = get_db_connection()

        conn.execute("""
            INSERT INTO posts (user_id, title, category, content)
            VALUES (?, ?, ?, ?)
        """, (
            session["user_id"],
            title,
            category,
            content
        ))

        conn.commit()
        conn.close()

        flash("Your blog post was published successfully!", "success")

        return redirect(url_for("dashboard"))

    return render_template("post_form.html", post=None)


# ==============================
# EDIT BLOG POST
# ==============================

@app.route("/edit-post/<int:post_id>", methods=["GET", "POST"])
@login_required
def edit_post(post_id):

    conn = get_db_connection()

    post = conn.execute("""
        SELECT * FROM posts
        WHERE id = ? AND user_id = ?
    """, (post_id, session["user_id"])).fetchone()

    if post is None:
        conn.close()
        flash("Post not found or you do not have permission.", "error")
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            conn.close()
            flash("Title and content are required.", "error")
            return render_template("post_form.html", post=post)

        if len(title) > 200:
            conn.close()
            flash("Title cannot exceed 200 characters.", "error")
            return render_template("post_form.html", post=post)

        if not category:
            category = "General"

        conn.execute("""
            UPDATE posts
            SET title = ?,
                category = ?,
                content = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ? AND user_id = ?
        """, (
            title,
            category,
            content,
            post_id,
            session["user_id"]
        ))

        conn.commit()
        conn.close()

        flash("Blog post updated successfully!", "success")

        return redirect(url_for("dashboard"))

    conn.close()

    return render_template("post_form.html", post=post)


# ==============================
# DELETE BLOG POST
# ==============================

@app.route("/delete-post/<int:post_id>", methods=["POST"])
@login_required
def delete_post(post_id):

    conn = get_db_connection()

    result = conn.execute("""
        DELETE FROM posts
        WHERE id = ? AND user_id = ?
    """, (post_id, session["user_id"]))

    conn.commit()
    conn.close()

    if result.rowcount > 0:
        flash("Blog post deleted successfully.", "success")
    else:
        flash("Post not found or permission denied.", "error")

    return redirect(url_for("dashboard"))


# ==============================
# LOGOUT
# ==============================

@app.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()

    flash("You have been logged out.", "success")

    return redirect(url_for("home"))


# ==============================
# RUN APPLICATION
# ==============================

init_db()

if __name__ == "__main__":
    app.run(debug=True)
