from . import views
from django.urls import path

app_name = 'testmodel'
urlpatterns = [
    path('network_data/', views.network_data, name='network_data'),
path('get_network_connections/', views.return_ajax, name='get_network_connections'),

]