from django.shortcuts import render, redirect
from minhaj_app.models import *

def BookInfo(request):
    if request.method == 'POST':
        r_title = request.POST.get('title')
        r_author = request.POST.get('author')
        r_category = request.POST.get('category')
        r_published_date = request.POST.get('published_date')

        books = BookModel.objects.create(
            title=r_title,
            author=r_author,
            category=r_category,
            published_date=r_published_date,
        )
        return redirect('book')
    
    books = BookModel.objects.all()
    context = {
        'books': books
    }
    return render(request, 'book.html', context)


def LibraryInfo(request):
    
    if  request.method == 'POST':

        r_name = request.POST.get('name')
        r_location = request.POST.get('location')
        r_total_books = request.POST.get('total_books')


        libraries = LibraryModel.objects.create(
            name=r_name,
            location=r_location,
            total_books=r_total_books,
        )
        return redirect('library')
    
    libraries = LibraryModel.objects.all()
    context = {
        'libraries': libraries
    } 
    return render(request,'library.html', context)



