from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('student/home/', views.student_home, name='student_home'),
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('student/d/', views.student_dashboard, name='student_d'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/d/', views.admin_dashboard, name='admin_d'),
    path('librarian/dashboard/', views.librarian_dashboard, name='librarian_dashboard'),
    path('librarian/d/', views.librarian_dashboard, name='librarian_d'),
    path('books/', views.viewbook, name='viewbook'),
    path('booklist/', views.viewbook, name='booklist'),
    path('books/add/', views.addbook, name='addbook'),
    path('bookadd/', views.addbook, name='bookadd'),
    path('books/edit/<int:book_id>/', views.editbook, name='editbook'),
    path('bookedit/<int:book_id>/', views.editbook, name='bookedit'),
    path('books/delete/<int:book_id>/', views.deletebook, name='deletebook'),
    path('bookdelete/<int:book_id>/', views.deletebook, name='bookdelete'),
]
