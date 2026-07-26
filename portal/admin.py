from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from .models import Area, PerfilUsuario, Programa


class PerfilUsuarioInline(admin.StackedInline):
    model = PerfilUsuario
    extra = 0
    can_delete = False


admin.site.unregister(User)


@admin.register(User)
class UsuarioAdmin(UserAdmin):
    inlines = (PerfilUsuarioInline,)


@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ("nombre",)
    search_fields = ("nombre",)


@admin.register(Programa)
class ProgramaAdmin(admin.ModelAdmin):
    list_display = (
        "nombre",
        "version",
        "activo",
        "fecha_subida",
    )

    list_filter = (
        "activo",
        "areas",
    )

    search_fields = (
        "nombre",
        "descripcion",
        "version",
    )

    filter_horizontal = ("areas",)