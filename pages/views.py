from django.shortcuts import render

def pagamentos(request):
    return render(request, 'pagamentos.html')

def assinaturas(request):
    return render(request, 'assinaturas.html')
