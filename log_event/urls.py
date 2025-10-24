from . import views
from django.urls import path

app_name = 'log_event'
urlpatterns = [
    path('select_accest/', views.select_accest, name="select_accest"),
    path('cmdlog/<int:asset_id>/', views.cmdlog, name="cmdlog"),
    path('update_cmdlog/<int:asset_id>/', views.update_cmdlog, name="update_cmdlog"),
    path('clean_cmdlog/<int:asset_id>/', views.clean_cmdlog, name="clean_cmdlog")
]