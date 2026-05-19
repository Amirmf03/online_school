from django.shortcuts import render

# Create your views here.

def sub(request):
    return render(request, 'subscription_app/pricing.html')