from django.urls import path
from .views import add_package

urlpatterns = [
    path('add/',add_package,name='add_package'),
]