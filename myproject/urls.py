# myproject/urls.py
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('', include('accounts.urls')),
   path('accounts/', include('accounts.urls')),  # נתיבים של accounts
    path('tasks/', include('task.urls', namespace='task')),  # נתיבים של task עם namespace
 ]


