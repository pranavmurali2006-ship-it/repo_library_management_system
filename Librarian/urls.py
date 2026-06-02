
from django.urls import path
from Accounts import views

urlpatterns = [
    path('', views.librarian_dashboard, name='librarian_home'),
    path('dashboard/', views.librarian_dashboard, name='librarian_dashboard_alt'),
    path('books/', views.viewbook, name='librarian_viewbook'),
    path('books/add/', views.addbook, name='librarian_addbook'),
    path('books/edit/<int:book_id>/', views.editbook, name='librarian_editbook'),
    path('books/delete/<int:book_id>/', views.deletebook, name='librarian_deletebook'),
]
