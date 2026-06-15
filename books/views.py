from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Book 
from .forms import bookForm      
def index(request):
    return HttpResponse("Hello, world. You're at the home index.")
def books(request):
    books_list=Book.objects.all() 
    return render(request, 'books_list.html', {'books': books_list})
def book_detail(request, id):
    return render(request, 'book_details.html', {'book': Book.objects.get(id=id)})


def edit_book(request, id):
        book=Book.objects.get(id=id)
        if request.method == 'GET':
          form=bookForm(instance=book)
          return render(request, 'update_book.html', {'form': form}) 
        if request.method == 'POST':
            form=bookForm(request.POST, instance=book)
            if form.is_valid():
                form.save() 
                return redirect('books:books_list')  
            
    
def delete_book(request, id):
    book=Book.objects.get(id=id)
    if book:
        book.delete() 
        return redirect('books:books_list')
    else:
        return HttpResponse("Book not found")   

    

def create_book(request):
        if request.method == 'GET':
            form=bookForm()
            return render(request, 'create_book.html', {'form': form} ) 
        if request.method == 'POST':
            form=bookForm(request.POST)
            if form.is_valid():
                form.save() 
                return redirect('books:books_list') 
    
    