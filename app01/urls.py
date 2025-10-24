from . import views
from django.urls import path, include

app_name = 'index'
urlpatterns = [
    path('index/', views.index, name='index'),
    ]