from django.shortcuts import render
from django.http import HttpResponse
from .models import *

def asosiy_dahifa(request):
    return HttpResponse("Asosiy sahifa")



def asosiy(request):
    context = {}
    return render(request, "salom.html", context)



def kitoblar(request):
    books = kitob.objects.all()
    context = {"kitoblar": books}
    return render(request, "books.html", context)


def cars(request):
    cars = car.objects.all()
    context = {'cars': cars}
    return render(request, "cars.html", context)

def personal(request):
    persons = person.objects.all()
    context = {'persons': persons}
    return render(request, "person.html", context)


def occupetion_view(request):
    occupation = occupetion.objects.all()
    context = {'ocception': occupation}
    return render(request, "occupation.html", context)




def home(request):
    telephones = Telephone.objects.all()
    return render(request, "phone.html", {"telephones": telephones})