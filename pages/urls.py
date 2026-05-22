from django.urls import path
from . import views

urlpatterns = [
    path('pagamentos/', views.pagamentos, name='pagamentos'),
    path('assinaturas/', views.assinaturas, name='assinaturas'),
    path('mapa/', views.mapa, name='mapa'),
]
