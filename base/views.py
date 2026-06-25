from django.shortcuts import render

def index(request):
    return render(request,"index.html")

def fr(request):
    return render(request,"fr.html")

def en(request):
    return render(request,"en.html")

def es(request):
    return render(request,"es.html")

def de(request):
    return render(request,"de.html")