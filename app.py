from flask import Flask, jsonify, abort, request

app = Flask(__name__)
#simple in-memory list
books = []

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

# run the app
@app.route('/books/<string:isbn>', methods=['GET'])
def get_book(isbn):
    book = next((b for b in books if b['isbn'] == isbn), None)
    if book is None:
        return jsonify({'error': 'Book not found'}), 404
    return jsonify(book)

@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    if not data or 'title' not in data or not data['title'].strip(): # checks if title is present and not empty 
        return jsonify({'error': 'Title is required and cannot be empty'}), 400
    isbn = data.get('isbn')
    if not isbn or any(b['isbn'] == isbn for b in books):
        return jsonify({'error': 'Valid unique ISBN is required'}), 400
    title = data['title']
    author = data.get('author', '')
    publication_year = data.get('publication_year', '')
    is_available = data.get('is_available', True)
    book = {
        'isbn': isbn,
        'title': title,
        'author': author,
        'publication_year': publication_year,
        'is_available': is_available
    }
    books.append(book)
    return jsonify(book), 201

@app.route('/books/<string:isbn>', methods=['PUT'])
def update_book(isbn):
    data = request.get_json()
    book = next((b for b in books if b['isbn'] == isbn), None)
    if book is None:
        return jsonify({'error': 'Book not found'}), 404
    if 'title' in data:
        if not data['title'].strip():
            return jsonify({'error': 'Title cannot be empty'}), 400
        book['title'] = data['title']
    if 'author' in data:
        book['author'] = data['author']
    if 'publication_year' in data:
        book['publication_year'] = data['publication_year']
    if 'is_available' in data:
        book['is_available'] = data['is_available']
    return jsonify(book)

@app.route('/books/<string:isbn>', methods=['DELETE'])
def delete_book(isbn):
    global books
    book = next((b for b in books if b['isbn'] == isbn), None)
    if book is None:
        return jsonify({'error': 'Book not found'}), 404
    books = [b for b in books if b['isbn'] != isbn]
    return jsonify({'message': 'Book deleted'})

 
    







@app.route('/')
def home():
    return "Welcome!"







# run the app
if __name__ == '__main__':
    app.run(debug=True)