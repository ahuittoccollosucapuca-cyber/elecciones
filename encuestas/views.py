from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from .models import Pregunta, Opcion
from .forms import PreguntaForm, OpcionForm

def lista_encuestas(request):
    preguntas = Pregunta.objects.all()
    return render(request, 'encuestas/lista.html', {'preguntas': preguntas})

def crear_pregunta(request):
    if request.method == 'POST':
        form = PreguntaForm(request.POST)
        if form.is_valid():
            nueva_pregunta = form.save()
            return redirect('crear_opcion_con_id', pregunta_id=nueva_pregunta.id)
    else:
        form = PreguntaForm()
    return render(request, 'encuestas/crear_pregunta.html', {'form': form})

def crear_opcion(request, pregunta_id=None):
    if request.method == 'POST':
        form = OpcionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            # Mantenemos el flujo continuo usando el ID enviado en el POST
            id_preg = request.POST.get('pregunta')
            return redirect('crear_opcion_con_id', pregunta_id=id_preg)
    else:
        datos_iniciales = {'pregunta': pregunta_id} if pregunta_id else {}
        form = OpcionForm(initial=datos_iniciales)
    
    return render(request, 'encuestas/crear_opcion.html', {'form': form, 'pregunta_id': pregunta_id})

def votar(request, opcion_id):
    if request.method == 'POST':
        opcion = get_object_or_404(Opcion, pk=opcion_id)
        opcion.votos += 1
        opcion.save()
    # Corrección: Quitar la coma después de redirect para evitar error de redirección
    return redirect('lista_encuestas')

def resultados_encuesta(request, pregunta_id):
    pregunta = get_object_or_404(Pregunta, pk=pregunta_id)
    votos_totales = pregunta.opciones.aggregate(Sum('votos'))['votos__sum'] or 0
    
    opciones_con_porcentaje = []
    for opcion in pregunta.opciones.all():
        porcentaje = (opcion.votos / votos_totales * 100) if votos_totales > 0 else 0
        opciones_con_porcentaje.append({
            'candidato': opcion.candidato,
            'votos': opcion.votos,
            'porcentaje': round(porcentaje, 2),
            'imagen': opcion.imagen
        })

    return render(request, 'encuestas/resultados.html', {
        'pregunta': pregunta,
        'votos_totales': votos_totales,
        'opciones': opciones_con_porcentaje
    })