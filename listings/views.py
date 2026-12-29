
from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return HttpResponse("Welcome to StayFinder")


def pg_list(request):

    pgs = [
        {"name": "Sunrise PG", "area": "Maninagar", "monthly_rent": 5000},
        {"name": "Royal PG", "area": "Satellite", "monthly_rent": 8000},
        {"name": "Comfort PG", "area": "Navrangpura", "monthly_rent": 6000},
        {"name": "Happy Home PG", "area": "Vastrapur", "monthly_rent": 9000},
        {"name": "Green View PG", "area": "Bopal", "monthly_rent": 4000},
        {"name": "City Stay PG", "area": "CG Road", "monthly_rent": 12000}
    ]

    return render(request, 'listings/pg_list.html', {'pgs': pgs})
