from django.urls import path
from django.contrib.auth import views as auth
from . import views
urlpatterns = [
 path('', views.home, name='home'), path('register/', views.register, name='register'),
 path('login/', auth.LoginView.as_view(template_name='assistant/login.html'), name='login'),
 path('logout/', auth.LogoutView.as_view(), name='logout'), path('dashboard/', views.dashboard, name='dashboard'),
 path('chat/', views.chat, name='chat'), path('trains/', views.trains, name='trains'), path('pnr/', views.pnr, name='pnr'),
 path('booking/', views.booking, name='booking'), path('my-bookings/', views.my_bookings, name='my_bookings'),
 path('support/', views.support, name='support'), path('history/', views.history, name='history'),
]
