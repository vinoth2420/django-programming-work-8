from django.shortcuts import render

# Create your views here.

def ListOfTrain(request):
    return render(request,'ListOfTrain.html')

