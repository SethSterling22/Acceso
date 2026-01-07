from django.db import models
from django.utils import timezone

# Modelo del usuario - pendiente a cambio de inicio de email para recordar
class Usuario(models.Model):
    ID_U = models.AutoField(primary_key=True)
    E_mail = models.CharField(max_length=69, unique=True)
    Nombre = models.CharField(max_length=69)
    Pass = models.TextField()
    Last_sesion = models.DateTimeField(default=timezone.now)
    Token = models.TextField()

###########################################################################################################
# Modelo de las credenciales de las cuentas
class Credenciales(models.Model):
    ID_C = models.AutoField(primary_key=True)
    Nombre = models.CharField(max_length=69) 
    Fecha = models.DateTimeField(default=timezone.now) # Última fecha de visualización de la credencial
    Pass = models.TextField()
    Tipo = models.TextField() # Tipo de credencial que se ha de entrar, ya sea de cuenta como tarjeta 
    User = models.TextField() # Nombre a quien pertenece la cuenta
    E_mail = models.TextField() # E-mail de la cuenta

    Vfecha = models.TextField() # Fecha de vencimiento de la tarjeta
    Ntarjeta = models.TextField() # Número de la tarjeta
    SNum = models.TextField() # Número secreto (Se maneja como "Pass")
    Pin = models.TextField() # Número de 4 dígitos de la tarjeta

    Nombre = models.ForeignKey('Cuentas', on_delete=models.CASCADE)
    ID_U = models.ForeignKey('Usuario', on_delete=models.CASCADE)

###########################################################################################################

# Modelo de las Cuentas para vincular con íconos y links de las páginas
class Cuentas(models.Model):
    Nombre = models.CharField(max_length=69) # Nombre de la aplicación
    Path = models.TextField() # Dirección de la imagen del ícono
    Link = models.TextField() # Link a la cuenta específica que hace referencia 
    Tipo = models.TextField(null=True) # Tipo de credencial que se ha de entrar, ya sea de cuenta como tarjeta 