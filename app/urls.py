
from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('create/', views.create_item, name='create'),
    path('update/<int:pk>/', views.update_item, name='update'),
    path('delete/<int:pk>/', views.delete_item, name='delete'),
]
