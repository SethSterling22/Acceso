from django.views.decorators.csrf import csrf_protect
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages

from .Crypt import *

######################## Manejo de usuarios ###############################

# Cierre de sesión
@csrf_protect
def logout_user(request):
    logout(request)
    message.success(request, ("Se ha desconectado con éxito"))
    return redirect('login')

# Inicio de sesión y registro
@csrf_protect
def login_or_signup(request):
    if request.method == 'POST':
        action = request.POST.get('action')

        #Entrada si el form es de login
        if action == 'login':
            email = request.POST.get('email', None)
            password = request.POST.get('password', None)
            if email and password:
                user = autenticar(email, password)
                if user:
                    return redirect('main')
                else:
                    messages.success(request, ("Hubo un error en las credenciales, vuelve a intentar"))
                    return redirect('login')

        # Entrada si el form es de registro
        elif action == 'signup':
            form = RegistroForm(request.POST)
            if form.is_valid():
                password = form.cleaned_data.get('Pass')
                password2 = request.POST.get('password2', None)
                if password == password2:
                    # print(form.cleaned_data)
                    
                    # Generar el token con hash del username y el email
                    # username = request.POST.get('Nombre', None)
                    # email = request.POST.get('E_mail', None)
                    # print(form.cleaned_data)
                
                    # Guardar la información del usuario
                    form.save()
                    return redirect('main')  # Redirige a la página de éxito después de guardar el usuario
                else:
                    messages.success(request, ("Las contraseñas no coinciden. Por favor, inténtalo de nuevo."))
                    return redirect('login') 
            else:
                for field, errors in form.errors.items():
                    for error in errors:
                        messages.success(request, f"{field}: {error}")
                # messages.success(request, ("Por favor, corrige los errores en el formulario."))
                return redirect('login')
    else:
        form = RegistroForm()
        
    return render(request, 'login.html', {'form': form})

######################## Manejo de usuarios ###############################

#Redirección a la página de main
@csrf_protect
def main_view(request):
    return render(request, 'main.html')