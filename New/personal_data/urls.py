from django.urls import path
from . import views
urlpatterns = [
    path('', views.personal_data, name = 'personal_data'),
    
]