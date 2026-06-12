from django.shortcuts import render, redirect
from django.http import HttpResponse
books_list=[
    {
        'id':0,
        'description':'Description 1', 
        'price':100,  
        'stock':100,
        'title':'Book 1',
        'author':'Author 1',
        'year':2000    
        

    },
    {
        'title':'Book 2',
        'author':'Author 2',
        'year':2001,
        'id':1,            
        'description':'Description 2', 
        'price':200,  
        'stock':200,
        
    },
    {
        'title':'Book 3',
        'author':'Author 3',
        'year':2002,
        'id':2,            
        'description':'Description 3', 
        'price':300,  
        'stock':300,
         
    }, 
]
def index(request):
    return HttpResponse("Hello, world. You're at the home index.")
def books(request):
   return render(request, 'books_list.html', {'books': books_list})
def book_detail(request, id):
    return render(request, 'book_details.html', {'book': books_list[id]})

def update_book(request, id ):
    if books_list[id] in books_list:
        book=books_list[id]
        return render(request, 'update_book.html', {'book': book}) 


def edit_book(request, id):
      if request.method == 'POST':
        print(request.POST)
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        stock = request.POST.get('stock')
        books_list[id] = {
            'id': id,
            'title': title,
            'author': author,
            'year': int(request.POST.get('year')),
            'description': request.POST.get('description'),
            'price': float(price),
            'stock': int(stock),
        } 
      return redirect('books:books_list')  
    
def delete_book(request, id):
    if books_list[id] in books_list:
        books_list.remove(books_list[id])
        return redirect('books:books_list')
    

def new_book_form(request):
        return render(request, 'create_book.html') 
    

def create_book(request):
        if request.method == 'POST':
            print(request.POST)
            title = request.POST.get('title')
            author = request.POST.get('author')
            price = request.POST.get('price')
            stock = request.POST.get('stock')
            books_list.append({
                'id': len(books_list),
                'title': title,
                'author': author,
                'year': int(request.POST.get('year')),
                'description': request.POST.get('description'),
                'price': float(price),
                'stock': int(stock),
            })
            return redirect('books:books_list') 
    