from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

from .forms import RegisterForm, BookForm
from .models import Book

def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('dashboard')
    return render(request, 'register.html', {'form': form})

@login_required
def dashboard(request):
    books = Book.objects.filter(user=request.user)

    paginator = Paginator(books, 5)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'dashboard.html', {'page_obj': page_obj})

@login_required
def add_book(request):
    form = BookForm(request.POST or None)
    if form.is_valid():
        book = form.save(commit=False)
        book.user = request.user
        book.save()
        return redirect('dashboard')
    return render(request, 'book_form.html', {'form': form})

@login_required
def edit_book(request, pk):
    book = get_object_or_404(Book, pk=pk, user=request.user)
    form = BookForm(request.POST or None, instance=book)
    if form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'book_form.html', {'form': form})

@login_required
def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk, user=request.user)
    if request.method == 'POST':
        book.delete()
        return redirect('dashboard')
    return render(request, 'confirm_delete.html', {'book': book})