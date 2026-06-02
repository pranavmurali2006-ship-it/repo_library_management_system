from django.contrib import messages
from django.contrib.auth.hashers import check_password, make_password
from django.shortcuts import get_object_or_404, redirect, render

from .models import book, studentTable, usertable


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        user = usertable.objects.filter(username=email).first()
        if user and (check_password(password, user.password) or password == user.password):
            role = user.role.strip().lower()
            request.session['user_id'] = user.id
            request.session['username'] = user.username
            request.session['role'] = role

            if role in ['admin', 'administrator']:
                return redirect('admin_dashboard')
            if role == 'librarian':
                return redirect('librarian_dashboard')
            if role == 'student':
                return redirect('student_dashboard')

            messages.error(request, 'Invalid user role.')
            return redirect('login')

        messages.error(request, 'Invalid email or password.')

    return render(request, 'Accounts/login.html')


def register_view(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        age = request.POST.get('age', '').strip()
        email = request.POST.get('email', '').strip()
        course = request.POST.get('course', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('register')

        if usertable.objects.filter(username=email).exists():
            messages.error(request, 'This email is already registered.')
            return redirect('register')

        studentTable.objects.create(
            name=name,
            age=age or None,
            email=email,
            course=course,
        )
        usertable.objects.create(
            username=email,
            password=make_password(password),
            role='student',
        )

        messages.success(request, 'Registration successful. Please login.')
        return redirect('login')

    return render(request, 'Accounts/register.html')


def admin_dashboard(request):
    if request.session.get('role') not in ['admin', 'administrator']:
        messages.error(request, 'Please login as admin.')
        return redirect('login')

    return render(request, 'Accounts/Admin_dashboard.html')


def librarian_dashboard(request):
    if request.session.get('role') != 'librarian':
        messages.error(request, 'Please login as librarian.')
        return redirect('login')

    return render(request, 'Accounts/Librarian_dashboard.html')


def student_dashboard(request):
    if request.session.get('role') != 'student':
        messages.error(request, 'Please login first.')
        return redirect('login')

    return render(request, 'Accounts/Student_dashboard.html')


def student_home(request):
    return student_dashboard(request)


def logout_view(request):
    request.session.flush()
    messages.success(request, 'Logged out successfully.')
    return redirect('login')


def viewbook(request):
    books = book.objects.all().order_by('title')
    return render(request, 'Librarian/booklist.html', {'books': books})


def addbook(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        author = request.POST.get('author', '').strip()
        category = request.POST.get('category', '').strip()
        publish_date = request.POST.get('publish_date', '')

        if not all([title, author, category, publish_date]):
            messages.error(request, 'Please fill all book details.')
            return redirect('/books/add/')

        book.objects.create(
            title=title,
            author=author,
            category=category,
            publish_date=publish_date,
        )
        messages.success(request, 'Book added successfully.')
        return redirect('/books/')

    return render(request, 'Librarian/bookadd.html')


def editbook(request, book_id):
    selected_book = get_object_or_404(book, id=book_id)

    if request.method == 'POST':
        selected_book.title = request.POST.get('title', '').strip()
        selected_book.author = request.POST.get('author', '').strip()
        selected_book.category = request.POST.get('category', '').strip()
        selected_book.publish_date = request.POST.get('publish_date', '')

        if not all([
            selected_book.title,
            selected_book.author,
            selected_book.category,
            selected_book.publish_date,
        ]):
            messages.error(request, 'Please fill all book details.')
            return redirect(f'/books/edit/{selected_book.id}/')

        selected_book.save()
        messages.success(request, 'Book updated successfully.')
        return redirect('/books/')

    return render(request, 'Librarian/bookedit.html', {'book': selected_book})


def deletebook(request, book_id):
    selected_book = get_object_or_404(book, id=book_id)

    if request.method == 'POST':
        selected_book.delete()
        messages.success(request, 'Book deleted successfully.')
        return redirect('/books/')

    return render(request, 'Librarian/bookdelete.html', {'book': selected_book})
