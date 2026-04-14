from django.urls import path
from .views import login_view, home_view, register_view, votar_view

urlpatterns = [
    path('login/', login_view, name='login'),
    path('home/', home_view, name='home'), # Nueva ruta
    path('register/', register_view, name='register'),
    path('votar/', votar_view, name='votar'),
]