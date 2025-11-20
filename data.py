import datetime
from datetime import date, timedelta
import bcrypt

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

users = [
    {
        'id': 1,
        'username': 'john_reader',
        'name': 'John Smith',
        'email': 'john@email.com',
        'location': 'North Campus',
        'join_date': '2024-01-15',
        'books_shared': 8,
        'books_borrowed': 5,
        'rating': 4.5,
        'password': hash_password('password123')
    },
    {
        'id': 2,
        'username': 'sarah_bookworm',
        'name': 'Sarah Johnson',
        'email': 'sarah@email.com',
        'location': 'South Campus',
        'join_date': '2024-02-20',
        'books_shared': 12,
        'books_borrowed': 3,
        'rating': 4.8,
        'password': hash_password('password123')
    },
    {
        'id': 3,
        'username': 'mike_librarian',
        'name': 'Mike Chen',
        'email': 'mike@email.com',
        'location': 'East Residence',
        'join_date': '2024-01-08',
        'books_shared': 15,
        'books_borrowed': 2,
        'rating': 4.9,
        'password': hash_password('password123')
    },
    {
        'id': 4,
        'username': 'emma_novelist',
        'name': 'Emma Wilson',
        'email': 'emma@email.com',
        'location': 'West Hall',
        'join_date': '2024-03-10',
        'books_shared': 6,
        'books_borrowed': 7,
        'rating': 4.3,
        'password': hash_password('password123')
    },
    {
        'id': 5,
        'username': 'alex_scholar',
        'name': 'Alex Rodriguez',
        'email': 'alex@email.com',
        'location': 'Central Library',
        'join_date': '2024-02-05',
        'books_shared': 10,
        'books_borrowed': 4,
        'rating': 4.6,
        'password': hash_password('password123')
    }
]


# Dummy Books Data
books = [
    {
        'id': 1,
        'title': 'The Great Gatsby',
        'author': 'F. Scott Fitzgerald',
        'genre': 'Classic',
        'condition': 'Good',
        'owner_id': 1,
        'owner_name': 'John Smith',
        'location': 'North Campus',
        'status': 'available',
        'description': 'A classic American novel about the Jazz Age.',
        'added_date': '2024-03-01',
        'image_url': '/static/book1.jpg'
    },
    {
        'id': 2,
        'title': 'To Kill a Mockingbird',
        'author': 'Harper Lee',
        'genre': 'Fiction',
        'condition': 'Excellent',
        'owner_id': 2,
        'owner_name': 'Sarah Johnson',
        'location': 'South Campus',
        'status': 'available',
        'description': 'A powerful story about racial inequality and moral growth.',
        'added_date': '2024-03-05',
        'image_url': '/static/book2.jpg'
    },
    {
        'id': 3,
        'title': '1984',
        'author': 'George Orwell',
        'genre': 'Dystopian',
        'condition': 'Good',
        'owner_id': 3,
        'owner_name': 'Mike Chen',
        'location': 'East Residence',
        'status': 'borrowed',
        'description': 'A dystopian social science fiction novel.',
        'added_date': '2024-02-28',
        'image_url': '/static/book3.jpg'
    },
    {
        'id': 4,
        'title': 'Pride and Prejudice',
        'author': 'Jane Austen',
        'genre': 'Romance',
        'condition': 'Very Good',
        'owner_id': 4,
        'owner_name': 'Emma Wilson',
        'location': 'West Hall',
        'status': 'available',
        'description': 'A romantic novel of manners.',
        'added_date': '2024-03-10',
        'image_url': '/static/book4.jpg'
    },
    {
        'id': 5,
        'title': 'The Hobbit',
        'author': 'J.R.R. Tolkien',
        'genre': 'Fantasy',
        'condition': 'Good',
        'owner_id': 5,
        'owner_name': 'Alex Rodriguez',
        'location': 'Central Library',
        'status': 'available',
        'description': 'A fantasy novel and children\'s book.',
        'added_date': '2024-03-08',
        'image_url': '/static/book5.jpg'
    },
    {
        'id': 6,
        'title': 'Harry Potter and the Philosopher\'s Stone',
        'author': 'J.K. Rowling',
        'genre': 'Fantasy',
        'condition': 'Excellent',
        'owner_id': 1,
        'owner_name': 'John Smith',
        'location': 'North Campus',
        'status': 'available',
        'description': 'The first book in the Harry Potter series.',
        'added_date': '2024-03-12',
        'image_url': '/static/book6.jpg'
    },
    {
        'id': 7,
        'title': 'The Catcher in the Rye',
        'author': 'J.D. Salinger',
        'genre': 'Fiction',
        'condition': 'Fair',
        'owner_id': 2,
        'owner_name': 'Sarah Johnson',
        'location': 'South Campus',
        'status': 'available',
        'description': 'A controversial novel about teenage rebellion.',
        'added_date': '2024-03-03',
        'image_url': '/static/book7.jpg'
    },
    {
        'id': 8,
        'title': 'Lord of the Flies',
        'author': 'William Golding',
        'genre': 'Fiction',
        'condition': 'Good',
        'owner_id': 3,
        'owner_name': 'Mike Chen',
        'location': 'East Residence',
        'status': 'borrowed',
        'description': 'A story about a group of British boys stranded on an uninhabited island.',
        'added_date': '2024-02-25',
        'image_url': '/static/book8.jpg'
    }
]

# Dummy Transactions
transactions = [
    {
        'id': 1,
        'book_id': 3,
        'book_title': '1984',
        'borrower_id': 4,
        'borrower_name': 'Emma Wilson',
        'owner_id': 3,
        'owner_name': 'Mike Chen',
        'borrow_date': '2024-03-15',
        'due_date': '2024-04-15',
        'return_date': None,
        'status': 'borrowed'
    },
    {
        'id': 2,
        'book_id': 8,
        'book_title': 'Lord of the Flies',
        'borrower_id': 1,
        'borrower_name': 'John Smith',
        'owner_id': 3,
        'owner_name': 'Mike Chen',
        'borrow_date': '2024-03-18',
        'due_date': '2024-04-18',
        'return_date': None,
        'status': 'borrowed'
    }
]

def get_user_by_id(user_id):
    return next((user for user in users if user['id'] == user_id), None)

def get_book_by_id(book_id):
    return next((book for book in books if book['id'] == book_id), None)

def get_books_by_owner(owner_id):
    return [book for book in books if book['owner_id'] == owner_id]

def get_available_books():
    return [book for book in books if book['status'] == 'available']

def get_books_by_genre(genre):
    return [book for book in books if book['genre'].lower() == genre.lower()]

def search_books(query):
    query = query.lower()
    return [book for book in books if query in book['title'].lower() or query in book['author'].lower()]