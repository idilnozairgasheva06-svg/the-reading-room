from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home_page'),
    path('catalog/', views.catalog, name='catalog'),
    path('about/', views.about, name='about_us')
]