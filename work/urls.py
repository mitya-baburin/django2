from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('ckeditor/', include('ckeditor_uploader.urls')),
    path('', RedirectView.as_view(url='employees/')),  
    path('employees/', include('employees.urls')),  
    path('workplaces/', include('workplaces.urls')),  
]    