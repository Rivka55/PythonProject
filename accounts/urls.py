
from django.urls import path
from . import views

urlpatterns = [
    # הרשמה / כניסה
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('choose-role/', views.choose_role, name='choose_role'),





]




