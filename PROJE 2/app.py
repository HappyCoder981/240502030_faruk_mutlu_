#proje_2_kütüphane
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ---Sınıf Yapıları ---
class Kitap:
    def __init__(self, name, author, year):
        self.name = name
        self.author = author
        self.year = year

class Library:
    def __init__(self):
        self.books = []
        # Deneme
        self.books.append(Kitap("Sefiller", "Victor Hugo", "1862"))
        self.books.append(Kitap("Nutuk", "Mustafa Kemal Atatürk", "1927"))

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, name):
        for book in self.books:
            if book.name.lower() == name.lower():
                self.books.remove(book)
                return True
        return False

    def search_by_name(self, name):
        results = []
        for book in self.books:
            if name.lower() in book.name.lower():
                results.append(book)
        return results

    def search_by_author(self, author):
        results = []
        for book in self.books:
            if author.lower() in book.author.lower():
                results.append(book)
        return results

# Kütüphane nesnesini global olarak oluşturuyoruz
library = Library()

# --- Web Yönlendirmeleri (Routes) ---
@app.route('/')
def index():
    # Ana sayfada tüm kitapları göster
    return render_template('index.html', books=library.books)

@app.route('/add', methods=['POST'])
def add():
    name = request.form.get('name')
    author = request.form.get('author')
    year = request.form.get('year')
    if name and author and year:
        new_book = Kitap(name, author, year)
        library.add_book(new_book)
    return redirect(url_for('index'))

@app.route('/delete', methods=['POST'])
def delete():
    name = request.form.get('name')
    library.remove_book(name)
    return redirect(url_for('index'))

@app.route('/search', methods=['POST'])
def search():
    query = request.form.get('query')
    search_type = request.form.get('type') # 'name' veya 'author'
    
    if search_type == 'name':
        results = library.search_by_name(query)
    else:
        results = library.search_by_author(query)
        
    # Arama sonuçlarını göstermek için aynı sayfayı filtrelenmiş liste ile yüklüyoruz
    return render_template('index.html', books=results, search_mode=True)

@app.route('/reset')
def reset():
    # Aramayı temizleyip ana sayfaya dön
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)