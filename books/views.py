from django.shortcuts import render, redirect
from .models import Book

def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/book_list.html', {'books': books})


def add_book(request):
    if request.method == 'POST':
        title = request.POST['title']
        author = request.POST['author']
        price = request.POST['price']

        Book.objects.create(
            title=title,
            author=author,
            price=price
        )

        return redirect('book_list')

    return render(request, 'books/add_book.html')


def update_book(request, id):
    book = Book.objects.get(id=id)

    if request.method == 'POST':
        book.title = request.POST['title']
        book.author = request.POST['author']
        book.price = request.POST['price']
        book.save()

        return redirect('book_list')

    return render(request, 'books/update_book.html', {'book': book})


def delete_book(request, id):
    if request.method == 'POST':
        book = Book.objects.get(id=id)
        book.delete()

    return redirect('book_list')