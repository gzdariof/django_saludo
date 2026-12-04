from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def saludo(request):
    return HttpResponse("<h1>¡Hola, mundo! Este es un saludo desde Django.</h1>")