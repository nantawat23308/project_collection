from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='main'),
    path('check/', views.check, name="check"),
    path('tosa/', views.check_tosa, name="check_tosa"),
    path('tosa/details/<int:id>', views.details, name='details'),
    path('testing/', views.testing, name="testing"),
    path('tosa/api/', views.get_tosa, name="api"),
]
