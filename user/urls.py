from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_user),
    path('create/', views.add_user),
    path('<str:id>/update/', views.update_user),
    path('<str:id>/delete/', views.delete_user),
]