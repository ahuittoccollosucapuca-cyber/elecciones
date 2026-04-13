from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_encuestas, name='lista_encuestas'),
    path('crear-pregunta/', views.crear_pregunta, name='crear_pregunta'),
    path('votar/<int:opcion_id>/', views.votar, name='votar'),
    path('crear-opcion/<int:pregunta_id>/', views.crear_opcion, name='crear_opcion_con_id'),
    path('crear-opcion/', views.crear_opcion, name='crear_opcion'),
    path('resultados/<int:pregunta_id>/', views.resultados_encuesta, name='resultados_encuesta'),
]