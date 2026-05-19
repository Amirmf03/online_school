from django.shortcuts import render

# Create your views here.

def blog(request):
    return render(request, 'blog_app/blog.html')

def blog_single(request):
    return render(request, 'blog_app/blog_single.html')
