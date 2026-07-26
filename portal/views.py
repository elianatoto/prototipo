import os

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, render

from .models import PerfilUsuario, Programa


@login_required
def inicio(request):
    area = None

    if request.user.is_superuser:
        programas = Programa.objects.filter(activo=True)
    else:
        try:
            area = request.user.perfil.area
        except PerfilUsuario.DoesNotExist:
            area = None

        if area:
            programas = Programa.objects.filter(
                activo=True,
                areas=area,
            ).distinct()
        else:
            programas = Programa.objects.none()

    contexto = {
        "programas": programas,
        "area": area,
    }

    return render(
        request,
        "portal/inicio.html",
        contexto,
    )


@login_required
def descargar_programa(request, programa_id):
    programa = get_object_or_404(
        Programa,
        id=programa_id,
        activo=True,
    )

    autorizado = request.user.is_superuser

    if not autorizado:
        try:
            area = request.user.perfil.area
        except PerfilUsuario.DoesNotExist:
            area = None

        if area:
            autorizado = programa.areas.filter(
                id=area.id
            ).exists()

    if not autorizado:
        raise PermissionDenied(
            "No tienes autorización para descargar este programa."
        )

    if not programa.archivo:
        raise Http404("El archivo no está disponible.")

    archivo = programa.archivo.open("rb")
    nombre_archivo = os.path.basename(programa.archivo.name)

    return FileResponse(
        archivo,
        as_attachment=True,
        filename=nombre_archivo,
    )