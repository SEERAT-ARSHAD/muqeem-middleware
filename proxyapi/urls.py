from django.urls import path
from .views import ProxyAPIView

urlpatterns = [
    path('proxy/', ProxyAPIView.as_view(), name='proxy-api'),
]
