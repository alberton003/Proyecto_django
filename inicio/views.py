from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.template import Template, Context

def inicio(request):

    doc_externo = open("/home/usuario/django/proyecto1/proyecto1/plantillas/plantilla.html")

    mensaje = "Estás en la pantalla de inicio"
    planti = Template(doc_externo.read())

    doc_externo.close()

    ctx = Context({"parrafo": mensaje})

    documento= planti.render(ctx)
    return HttpResponse(documento)