from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib import messages
from django.http import JsonResponse

from .forms import RegistroForm, ReservaForm
from .models import Aula, Reserva, Mensaje


# ----------------------------
#  INICIO
# ----------------------------
@login_required
def inicio(request):
    return render(request, 'turnos/inicio.html')


# ----------------------------
#  AULAS DISPONIBLES
# ----------------------------
@login_required
def aulas_disponibles(request):
    aulas = Aula.objects.all()

    fecha = request.GET.get('fecha')
    hora = request.GET.get('hora')

    if fecha and hora:
        reservas = Reserva.objects.filter(fecha=fecha).filter(
            Q(hora_inicio__lt=hora) & Q(hora_fin__gt=hora)
        ).exclude(estado='cancelado')

        aulas_ocupadas = reservas.values_list('aula_id', flat=True)
        aulas = aulas.exclude(id__in=aulas_ocupadas)

    return render(request, 'turnos/aulas_disponibles.html', {'aulas': aulas})


# ----------------------------
#  RESERVAR AULA
# ----------------------------
@login_required
def reservar(request):
    initial = {}

    # Prefill automatically
    if request.GET.get('aula'):
        initial['aula'] = request.GET.get('aula')

    if request.GET.get('fecha'):
        initial['fecha'] = request.GET.get('fecha')

    form = ReservaForm(request.POST or None, initial=initial)

    if request.method == 'POST' and form.is_valid():
        reserva = form.save(commit=False)
        reserva.usuario = request.user

        # Validación: la hora fin debe ser mayor a la hora inicio
        if reserva.hora_fin <= reserva.hora_inicio:
            messages.error(request, 'La hora de fin debe ser posterior a la hora de inicio.')
            return render(request, 'turnos/reservar.html', {'form': form})

        # Validación: evitar choques
        existe = Reserva.objects.filter(
            aula=reserva.aula,
            fecha=reserva.fecha,
        ).filter(
            Q(hora_inicio__lt=reserva.hora_fin) &
            Q(hora_fin__gt=reserva.hora_inicio)
        ).exclude(estado='cancelado').exists()

        if existe:
            messages.error(request, 'Este horario ya está reservado para esa aula.')
            return render(request, 'turnos/reservar.html', {'form': form})

        reserva.save()
        messages.success(request, 'Reserva creada correctamente.')
        return redirect('mis_reservas')

    return render(request, 'turnos/reservar.html', {'form': form})


# ----------------------------
#  MIS RESERVAS
# ----------------------------
@login_required
def mis_reservas(request):
    reservas = Reserva.objects.filter(usuario=request.user).order_by('-fecha', 'hora_inicio')
    return render(request, 'turnos/mis_reservas.html', {'reservas': reservas})


# ----------------------------
#  CANCELAR RESERVA
# ----------------------------
@login_required
def cancelar_reserva(request, pk):
    reserva = get_object_or_404(Reserva, pk=pk, usuario=request.user)

    if request.method == 'POST':
        reserva.estado = 'cancelado'
        reserva.save()
        messages.success(request, 'Reserva cancelada.')
        return redirect('mis_reservas')

    return render(request, 'turnos/cancelar_confirm.html', {'reserva': reserva})


# ----------------------------
#  MENSAJES
# ----------------------------
@login_required
def mensajes(request):
    mensajes_db = Mensaje.objects.all().order_by('-id')
    return render(request, 'turnos/mensajes.html', {'mensajes': mensajes_db})


# ----------------------------
#  CALENDARIO JSON (FullCalendar)
# ----------------------------
@login_required
def events_json(request):
    events = []

    reservas = Reserva.objects.exclude(estado='cancelado')

    for r in reservas:
        events.append({
            'id': r.id,
            'title': f"{r.aula.nombre} ({r.usuario.username})",
            'start': f"{r.fecha}T{r.hora_inicio}",
            'end': f"{r.fecha}T{r.hora_fin}",
        })

    return JsonResponse(events, safe=False)


# ----------------------------
#  CALENDARIO PRINCIPAL (VISTA HTML)
# ----------------------------
@login_required
def calendario(request):
    return render(request, "turnos/calendario.html")
