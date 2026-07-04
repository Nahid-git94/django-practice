from django.urls import path
from . import views
urlpatterns = [
    path('', views.self_skills, name = 'skill'),
]