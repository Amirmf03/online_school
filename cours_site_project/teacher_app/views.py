from django.shortcuts import render

# Create your views here.

def instructor(request):
    return render(request, 'teacher_app/instructor.html')

def ins(request):
    return render(request, 'teacher_app/ins_details.html')