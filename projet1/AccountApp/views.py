from django.shortcuts import render

from django.http import HttpResponse, request

from AccountApp.models import Speciality
from django.views.generic import ListView

from django.urls import reverse_lazy
# Create your views here.


def home(req, name):
    return HttpResponse(f"Hello, {name}!")

#def listSpecialities(req):
  #  liste=Speciality.objects.all()
    #return render(req, 'accounts/liste.html', {'specialities': liste})

class SpecialityListView(ListView):
    model = Speciality
    template_name = 'accounts/liste.html'
    context_object_name = 'specialities'

def detailSpeciality(req, id):
        try :
            speciality = Speciality.objects.get(id=id)
            liste_doc=speciality.doctors.all()
        except Speciality.DoesNotExist:
            return HttpResponse("Speciality not found", status=404)
        return render(req, 'accounts/detail.html', {'speciality': speciality, 'doctors': liste_doc})

class addSpecialityView(ListView):
    model = Speciality
    template_name = 'accounts/form.html'
    fields='__all__'
    success_url = reverse_lazy('list_specialities')