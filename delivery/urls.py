from django.urls import path
from .views import run_delivery,upload_json


urlpatterns = [
    path('run/',run_delivery,name='run_delivery'),
    path('upload-json/',upload_json,name='upload_json'),
]