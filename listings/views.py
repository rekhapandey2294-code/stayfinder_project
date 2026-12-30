from django.http import Http404
from django.shortcuts import render

PGS = [
    {"id": 1, "name": "Sunrise PG", "area": "Maninagar", "monthly_rent": 5000},
    {"id": 2, "name": "Royal PG", "area": "Satellite", "monthly_rent": 8000},
    {"id": 3, "name": "Comfort PG", "area": "Navrangpura", "monthly_rent": 6000},
    {"id": 4, "name": "Happy Home PG", "area": "Vastrapur", "monthly_rent": 9000},
    {"id": 5, "name": "Green View PG", "area": "Bopal", "monthly_rent": 4000},
    {"id": 6, "name": "City Stay PG", "area": "CG Road", "monthly_rent": 12000},
]


def home(request):
    return render(request, 'listings/home.html')


def pg_list(request):
    return render(request, 'listings/pg_list.html', {'pgs': PGS})


def pg_detail(request, pg_id):
    pg = next((item for item in PGS if item["id"] == pg_id), None)
    if pg is None:
        raise Http404("PG not found")
    return render(request, 'listings/pg_detail.html', {'pg': pg})
