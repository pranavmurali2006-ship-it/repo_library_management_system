from django.contrib import admin

# Register your models here.
from.models import *
admin.site.register(usertable)
admin.site.register(studentTable)
admin.site.register(LibrarianTable)
admin.site.register(book)
