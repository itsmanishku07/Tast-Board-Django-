from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('', views.asset_list, name='list'),
    path('create/', views.asset_create, name='create'),
    path('<int:pk>/update/', views.asset_update, name='update'),
    path('<int:pk>/delete/', views.asset_delete, name='delete'),
]
