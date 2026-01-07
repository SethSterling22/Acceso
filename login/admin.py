from django.contrib import admin
from .models import Usuario, Credenciales, Cuentas

admin.site.register(Usuario)
admin.site.register(Credenciales)
admin.site.register(Cuentas)
