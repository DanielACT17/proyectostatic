from django.shortcuts import render
from datetime import datetime
# Create your views here.
def index(request):
    fecha = datetime.now().strftime("%Y")
    contexto = {'annio':fecha}
    return render(request, 'web/index.html', contexto)

def talleres(request):
    fecha = datetime.now().strftime("%Y")
    contexto = {'annio':fecha}
    return render(request, 'web/talleres.html', contexto)