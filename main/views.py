from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def hello_view(request):
    if request.method == 'POST':
        return HttpResponse("你点击了按钮！Hello, World!")
    return render(request, 'main/home.html')