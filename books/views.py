from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect

from .models import Book
from .forms import bookForm, SignUpForm


def is_owner(user, book):
    return book.user == user


def index(request):
    return HttpResponse("Hello, world. You're at the home index.")


def books(request):
    books_list = Book.objects.all()
    return render(request, 'books_list.html', {'books': books_list})


def book_detail(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'book_details.html', {'book': book})


@login_required(login_url='books:login')
def edit_book(request, id):
    book = get_object_or_404(Book, id=id)

    if not is_owner(request.user, book):
      messages.error(request, "You are not allowed to edit this book.")
      return redirect('books:books_list')

    if request.method == 'POST':
        form = bookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('books:books_list')
    else:
        form = bookForm(instance=book)

    return render(request, 'update_book.html', {'form': form})


@login_required(login_url='books:login')
def delete_book(request, id):
    book = get_object_or_404(Book, id=id)

    if not is_owner(request.user, book):
     messages.error(request, "You are not allowed to delete this book.")
     return redirect('books:books_list')

    book.delete()
    return redirect('books:books_list')


@login_required(login_url='books:login')
def create_book(request):
    if request.method == 'POST':
        form = bookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.user = request.user
            book.save()
            form.save_m2m()  
            return redirect('books:books_list')
    else:
        form = bookForm()

    return render(request, 'create_book.html', {'form': form})


def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully")
            return redirect("books:login")
    else:
        form = SignUpForm()

    return render(request, "signup.html", {"form": form})


def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect("books:books_list")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


def logout(request):
    auth_logout(request)
    return redirect("books:login")