from django.shortcuts import render

def pagamentos(request):
    return render(request, 'pagamentos.html')

def assinaturas(request):
    return render(request, 'assinaturas.html')

def mapa(request):
    return render(request, 'mapa.html')
