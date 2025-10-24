from . import views
from django.urls import path

app_name = 'login'
urlpatterns = [
    path('', views.login),
    path('login/', views.login, name='login'),
    path('index/', views.index, name='index'),
    path('logout/', views.logout, name='logout'),

]