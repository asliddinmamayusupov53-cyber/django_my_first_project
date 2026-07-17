from django.urls import path
from .views import asosiy_dahifa, asosiy, kitoblar, cars, personal, occupetion_view, home

urlpatterns = [
    path('asosiy', asosiy_dahifa),
    path('', asosiy),
    path('kitob/', kitoblar, name='kitobcha'),
    path('cars/', cars, name='cars'),
    path('person/', personal, name='person'),
    path('occupetion/', occupetion_view, name='occupetion'),
    path('telephones/', home, name='home'),
]
