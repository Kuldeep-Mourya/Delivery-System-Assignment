from django.urls import path
from .views import add_warehouse
from django.conf.urls.static import static
from django.conf import settings

urlpatterns=[
  path('add/',add_warehouse, name='add_warehouse')
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)