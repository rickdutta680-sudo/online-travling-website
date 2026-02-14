
from django.contrib import admin
from django.urls import path,include
from .views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/',home),
    path('about/',about),
    path('',login),
    path('contact/',contact),
    path('package/',package),
    path('tdetails/',tdetails),
    path('book/',book),
    path('delete/<int:id>',delete),
    path('edit/<int:id>',edit),
    path('update/<int:id>',update),
    path('login/',login),
    path('signup/',signup),
    path('logout/',logout),
]
