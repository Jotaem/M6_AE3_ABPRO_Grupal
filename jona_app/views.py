from django.shortcuts import render

def home(request):
    # Este es el diccionario de contexto que se pasa al template.
    # La clave 'mensaje' corresponde a {{ mensaje }} en el HTML.
    contexto = {'mensaje': '¡Hola desde Django!'}
    return render(request, 'jona_app/home.html', contexto)
