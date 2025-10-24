from . import views
from django.urls import path
app_name = 'users'
urlpatterns = [
    path('user_list/', views.users_list,name="user_list"),
    path('user_add/', views.users_add,name="user_add"),
    path('user_update/<int:user_id>/', views.users_update,name="user_update"),
    path('add_service/', views.add_service,name="add_service"),
    path('add_service_account/', views.add_service_account,name="add_service_account"),


]