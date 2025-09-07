from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),     # Root shows login page
    path('home/', views.home, name='home'),       # Home after login
    path('translate/', views.translate_text, name='translate_text'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),
    path('history/', views.history, name='history'),
path('history/delete/<int:id>/', views.delete_history, name='delete_history'),
]
