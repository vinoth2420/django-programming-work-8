from django.shortcuts import render

# Create your views here.

def ListOfBus(request):
    return render(request,'ListOfBus.html')

