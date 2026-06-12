from django.urls import path
from . import views               
app_name = 'books'
urlpatterns = [
    path('', views.index, name='index'),
    path('books/', views.books, name='books_list'), 
    path('books/<int:id>/', views.book_detail, name='book_detail'), 
    path('books/<int:id>/edit/', views.edit_book, name='edit_book'),     
    path('books/<int:id>/delete/', views.delete_book, name='delete_book'),  
    path('books/<int:id>/update/', views.update_book, name='update_book'),       
    path('books/create/', views.create_book, name='create_book'),  
    path('books/new/', views.new_book_form, name='new_book_form'),       
]       
