from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login, name='login'),
    path('add/', views.add_student),
    path('view/', views.view_students),
    path('delete/<int:id>/', views.delete_student),
]
