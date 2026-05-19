from django.urls import path
from . import views

app_name = 'blog_app'

urlpatterns = [
    path('blog/', views.blog, name='blog'),
    path('blog_single/', views.blog_single, name='blog_single'),
]