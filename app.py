from flask import Flask, render_template, request, redirect, url_for, session, flash
from data import users, books, transactions, get_user_by_id, get_book_by_id, get_available_books, get_books_by_genre, search_books
import bcrypt

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this in production!

# Helper function to hash passwords
def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

def check_password(hashed_password, user_password):
    return bcrypt.checkpw(user_password.encode('utf-8'), hashed_password)

# Find user by username or email
def find_user_by_username_or_email(identifier):
    for user in users:
        if user['username'] == identifier or user['email'] == identifier:
            return user
    return None

@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    available_books = get_available_books()
    recent_books = books[:4]
    return render_template('index.html', 
                         books=available_books, 
                         recent_books=recent_books,
                         current_user=get_user_by_id(session['user_id']))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        identifier = request.form['identifier']
        password = request.form['password']
        
        user = find_user_by_username_or_email(identifier)
        
        if user and check_password(user['password'], password):
            session['user_id'] = user['id']
            flash('Login successful!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid username/email or password', 'error')
    
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        name = request.form['name']
        location = request.form['location']
        
        # Check if passwords match
        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return render_template('signup.html')
        
        # Check if username or email already exists
        if find_user_by_username_or_email(username) or find_user_by_username_or_email(email):
            flash('Username or email already exists!', 'error')
            return render_template('signup.html')
        
        # Create new user
        new_user = {
            'id': len(users) + 1,
            'username': username,
            'name': name,
            'email': email,
            'location': location,
            'password': hash_password(password),
            'join_date': '2024-03-20',  # Current date
            'books_shared': 0,
            'books_borrowed': 0,
            'rating': 5.0
        }
        
        users.append(new_user)
        flash('Account created successfully! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))

@app.route('/books')
def all_books():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    genre = request.args.get('genre')
    search_query = request.args.get('search')
    
    if genre:
        filtered_books = get_books_by_genre(genre)
    elif search_query:
        filtered_books = search_books(search_query)
    else:
        filtered_books = books
    
    genres = list(set(book['genre'] for book in books))
    
    return render_template('books.html', 
                         books=filtered_books,
                         genres=genres,
                         current_user=get_user_by_id(session['user_id']))

@app.route('/book/<int:book_id>')
def book_detail(book_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    book = get_book_by_id(book_id)
    if not book:
        return "Book not found", 404
    
    owner = get_user_by_id(book['owner_id'])
    return render_template('book_detail.html', 
                         book=book, 
                         owner=owner,
                         current_user=get_user_by_id(session['user_id']))

@app.route('/profile/<int:user_id>')
def user_profile(user_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user = get_user_by_id(user_id)
    if not user:
        return "User not found", 404
    
    user_books = [book for book in books if book['owner_id'] == user_id]
    return render_template('profile.html', 
                         user=user, 
                         user_books=user_books,
                         current_user=get_user_by_id(session['user_id']))

@app.route('/add-book', methods=['GET', 'POST'])
def add_book():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        new_book = {
            'id': len(books) + 1,
            'title': request.form['title'],
            'author': request.form['author'],
            'genre': request.form['genre'],
            'condition': request.form['condition'],
            'owner_id': session['user_id'],
            'owner_name': get_user_by_id(session['user_id'])['name'],
            'location': request.form['location'],
            'status': 'available',
            'description': request.form['description'],
            'added_date': '2024-03-20',
            'image_url': '/static/book_default.jpg'
        }
        books.append(new_book)
        flash('Book added successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('add_book.html', current_user=get_user_by_id(session['user_id']))

@app.route('/borrow/<int:book_id>')
def borrow_book(book_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    book = get_book_by_id(book_id)
    if book and book['status'] == 'available':
        book['status'] = 'borrowed'
        flash('Book borrowing request sent!', 'success')
    return redirect(url_for('book_detail', book_id=book_id))

if __name__ == '__main__':
    app.run(debug=True)