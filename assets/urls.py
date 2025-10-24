from . import views
from django.urls import path

app_name = 'assets'
urlpatterns = [
    path('hardware/', views.get_hardware_assets, name='hardware'),
    path('hardware/add/', views.add_hardware_assets, name='hardware_add'),
    path('hardware/del/<int:asset_id>/', views.del_hardware_assets, name='hardware_del'),
    path('hardware/update/<int:asset_id>/', views.update_hardware_assets, name='hardware_update'),
    path('hardware/detail/<int:asset_id>/', views.detail_hardware_assets, name='hardware_detail'),
    # path('jwtlogin/', views.Jwtlogin, name='Jwtlogin'),
   # path('logout/', views.logout, name='logout'),
   # path('changepasswd/', views.change_passwd, name='changepasswd'),
   # path('userinfo/', views.user_info, name='userinfo'),
]