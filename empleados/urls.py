from django.urls import path
from empleados import views

urlpatterns = [
    path('', views.home, name='home'),
    # path('employe/', views.employee_data, name='employe'),
    path('employe_list/', views.employee_list, name='employe_list'),  
    path('employe_detail/<int:pk>/', views.employee_detail, name='employe_detail'),
    path('employe_delete/<int:pk>/', views.employee_delete, name='employe_delete'),
    path('employee_create/', views.employee_create, name='employee_create'),   
]  