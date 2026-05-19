from django.shortcuts import render

# Create your views here.

def contact(request):
    return render(request, 'contact_app/contact.html')

def faq(request):
    return render(request, 'contact_app/faq.html')
