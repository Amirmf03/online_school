from django.urls import path
from . import views

app_name = 'teacher_app'

urlpatterns = [
    path('ins/', views.ins, name='ins'),
    path('instructor/', views.instructor, name='instructor'),
]