from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def thank(request):
    return render(request, 'thank-you.html')

def about(request):
    return render(request, 'about.html')