from django.http import HttpResponse
import datetime
from django.template import Template,Context


def saludo(request):
    doc_externo = open("/home/usuario/django/proyecto1/proyecto1/plantillas/plantilla.html")

    nombre="juan"
    planti = Template(doc_externo.read())

    doc_externo.close()

    ctx=Context({"nombre_persona":nombre})

    documento = planti.render(ctx)


    return HttpResponse(documento)


# return HttpResponse("Hola Mundo Alberto! \n") 
def calculaedad(request,agno,edad):
    hoy=datetime.today()
    return HttpResponse( edad + hoy.year - agno)


