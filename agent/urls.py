from django.urls import path
from .views import add_agent

urlpatterns = [
    path('add/',add_agent,name='add_agent'),
]