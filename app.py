from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Setup (SQLite use kar rahe hain for simplicity)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Book Model
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    genre = db.Column(db.String(50))
    pub_year = db.Column(db.Integer)
    is_available = db.Column(db.Boolean, default=True)

# Database create karne ke liye
with app.app_context():
    db.create_all()

# --- ROUTES ---

# 1. Add a New Book (POST)
@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    new_book = Book(
        title=data['title'],
        author=data['author'],
        genre=data.get('genre'),
        pub_year=data.get('pub_year'),
        is_available=data.get('availability', True)
    )
    db.session.add(new_book)
    db.session.commit()
    return jsonify({"message": "Book added successfully!"}), 201

# 2. Get All Books & Search (GET)
@app.route('/books', methods=['GET'])
def get_books():
    title_query = request.args.get('title')
    author_query = request.args.get('author')
    
    query = Book.query
    if title_query:
        query = query.filter(Book.title.contains(title_query))
    if author_query:
        query = query.filter(Book.author.contains(author_query))
        
    books = query.all()
    output = []
    for b in books:
        output.append({
            "id": b.id, "title": b.title, "author": b.author, 
            "genre": b.genre, "year": b.pub_year, "available": b.is_available
        })
    return jsonify(output)

# 3. Update Book (PUT)
@app.route('/books/<int:id>', methods=['PUT'])
def update_book(id):
    book = Book.query.get_or_404(id)
    data = request.get_json()
    book.title = data.get('title', book.title)
    book.is_available = data.get('availability', book.is_available)
    db.session.commit()
    return jsonify({"message": "Book updated!"})

# 4. Delete Book (DELETE)
@app.route('/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    book = Book.query.get_or_404(id)
    db.session.commit()
    db.session.delete(book)
    return jsonify({"message": "Book deleted!"})

if __name__ == '__main__':
    app.run(debug=True)