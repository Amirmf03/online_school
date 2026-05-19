from django.urls import path
from . import views

app_name = 'subscription_app'
urlpatterns = [
    path('sub/', views.sub, name='subscription'),
]