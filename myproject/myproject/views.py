#from django.http import HttpResponse
from django.shortcuts import render

def homapage(request):
   # return HttpResponse('Hello there am a newbe in django')
  return render(request,'home.html')
def about(request):
   # return HttpResponse('This is the about page')
    return render (request,'about.html')
