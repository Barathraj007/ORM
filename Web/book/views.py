from django.shortcuts import render, HttpResponse
def home(request):
    print("Hello world!!")
    return HttpResponse("Hello")
def about (request):
    return render()
    

# Create your views here.
