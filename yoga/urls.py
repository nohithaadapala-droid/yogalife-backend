from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('yoga/', views.yoga_list, name='yoga'),
    path('bmi/', views.bmi, name='bmi'),
    path('wellness/', views.wellness, name='wellness'),
]