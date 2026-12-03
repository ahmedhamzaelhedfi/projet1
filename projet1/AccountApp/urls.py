from django.urls import path
from AccountApp.views import *


urlpatterns = [
    path('home/<str:name>/', home, name='home'),
    #path('specialities/', listSpecialities, name='list_specialities'),
    path('specialities/', SpecialityListView.as_view(), name='list_specialities'),
    path('specialities/<int:id>/', detailSpeciality, name='detail_speciality'),
    path('specialities/create/', addSpecialityView.as_view(), name='create_speciality'),
]
