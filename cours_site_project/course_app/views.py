from django.shortcuts import render

# Create your views here.

def courses(request):
    return render(request, 'course_app/course.html')

def course_details(request):
    return render(request, 'course_app/course_details.html')