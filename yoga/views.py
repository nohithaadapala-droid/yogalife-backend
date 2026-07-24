from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def yoga_list(request):
    return render(request, 'yoga_list.html')


def bmi(request):
    return render(request, 'bmi.html')


def wellness(request):
    return render(request, 'wellness.html')