from django.urls import path
from autenticacion import views

urlpatterns = [
    path('register/', views.register_user, name='register'),
    path('login/', views.custom_login, name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout')
]