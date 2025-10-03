from django.shortcuts import render

def index(request):
    estudiantes = [
        {"nombre": "Alice", "edad": 20, "carrera": "Ingeniería Informática"},
        {"nombre": "Bob", "edad": 22, "carrera": "Diseño Gráfico"},
        {"nombre": "Charlie", "edad": 21, "carrera": "Administración de Empresas"},
    ]
    contexto = {'estudiantes': estudiantes}
    return render(request, 'index.html', contexto)


# Create your views here.
