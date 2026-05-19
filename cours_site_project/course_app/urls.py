from django.urls import path
from . import views

app_name = 'course_app'
urlpatterns = [
    path('course', views.courses, name='courses'),
    path('course_details', views.course_details, name='course_details'),
]