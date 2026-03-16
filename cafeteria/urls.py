from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('', views.landing, name='cafeteria_landing'),
    path(
        'login/',
        auth_views.LoginView.as_view(template_name='registration/login.html'),
        name='cafeteria_login',
    ),
    path('logout/', auth_views.LogoutView.as_view(), name='cafeteria_logout'),
    path('secret-menu/', views.secret_menu, name='cafeteria_secret_menu'),
]
