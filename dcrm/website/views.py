from django.shortcuts import redirect, render
# pyrefly: ignore [missing-import]
from .models import Record, HistorialLona
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# pyrefly: ignore [missing-import]
from .forms import UserRegisterForm, RecordForm, HistorialLonaForm, UpdateUserForm


# =============================================
# Decorador auxiliar para verificar rol de Staff/Admin
# Se usa en vistas que solo deben ser accesibles por administradores.
# =============================================
def staff_required(view_func):
    """Decorador que verifica que el usuario sea staff/admin.
    Si no lo es, redirige al home con un mensaje de error de permisos."""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            messages.error(request, "⛔ No tienes permisos de administrador para acceder a esta sección.")
            return redirect('home')
        return view_func(request, *args, **kwargs)
    wrapper.__name__ = view_func.__name__
    wrapper.__doc__ = view_func.__doc__
    return wrapper


# =============================================
# AUTENTICACIÓN: Login, Logout, Registro
# =============================================

def home(request):
    """Vista principal. Muestra login si no está autenticado,
    o la tabla de registros si ya inició sesión."""
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Mensaje diferenciado según el rol del usuario
            if user.is_staff:
                messages.success(request, f"Bienvenido, Administrador {user.username} 🛡️")
            else:
                messages.success(request, f"Bienvenido, {user.username} ✨")
            return redirect('user_profile')
        else:
            messages.error(request, " las credenciales son invalidas !!📢")
            return render(request, 'home.html', {})
    else:
        records = Record.objects.all()
        return render(request, 'home.html', {'records': records})


def login_user(request):
    pass


def logout_user(request):
    logout(request)
    messages.success(request, "cerraste la session correctamente")
    return redirect('home')


def register_user(request):
    """Registro de nuevos usuarios.
    - Si un admin (is_staff) crea el usuario, redirige a la lista de usuarios.
    - Si es auto-registro público, redirige al login."""
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()

            Record.objects.create(
                first_name=form.cleaned_data.get('first_name', ''),
                last_name=form.cleaned_data.get('last_name', ''),
                email=form.cleaned_data.get('email', ''),
                phone_number=form.cleaned_data.get('phone', ''),
                address=form.cleaned_data.get('address', ''),
                city=form.cleaned_data.get('city', ''),
                state=form.cleaned_data.get('state', ''),
                zip_code=form.cleaned_data.get('zip_code', '')
            )
            messages.success(request, "Usuario registrado exitosamente.")

            # Si un admin está creando el usuario, devolver a la lista.
            # Si es alguien registrándose por su cuenta, devolver al inicio para que inicie sesión manual.
            if request.user.is_authenticated and request.user.is_staff:
                return redirect('users_list')
            else:
                return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {'form': form})


# =============================================
# CRUD RECORDS (Clientes/Contactos)
# Ver: cualquier usuario autenticado
# Crear/Editar/Eliminar: solo Staff/Admin
# =============================================

@login_required(login_url='home')
def customer_record(request, pk):
    """Ver detalle de un registro. Accesible por cualquier usuario autenticado."""
    customer_record = Record.objects.get(id=pk)
    return render(request, 'record.html', {'customer_record': customer_record})


@login_required(login_url='home')
@staff_required
def delete_record(request, pk):
    """Eliminar un registro. Solo accesible por Staff/Admin."""
    delete_it = Record.objects.get(id=pk)
    delete_it.delete()
    messages.success(request, "registro eliminado correctamente")
    return redirect('home')


@login_required(login_url='home')
@staff_required
def update_record(request, pk):
    """Editar un registro. Solo accesible por Staff/Admin."""
    current_record = Record.objects.get(id=pk)
    form = RecordForm(request.POST or None, instance=current_record)
    if form.is_valid():
        form.save()
        messages.success(request, "registro actualizado correctamente")
        return redirect('home')
    return render(request, 'update_record.html', {'form': form})


@login_required(login_url='home')
@staff_required
def add_record(request):
    """Añadir un nuevo registro. Solo accesible por Staff/Admin."""
    form = RecordForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Registro añadido correctamente")
            return redirect('home')
    return render(request, 'add_record.html', {'form': form})


# =============================================
# CRUD HISTORIAL LONAS
# Ver: cualquier usuario autenticado
# Crear/Editar/Eliminar: solo Staff/Admin
# =============================================

@login_required(login_url='home')
def historial_lonas_list(request):
    """Ver listado de historial de lonas. Accesible por cualquier usuario autenticado."""
    registros = HistorialLona.objects.all().order_by('-creado_en')
    return render(request, 'historial_lonas.html', {'registros': registros})


@login_required(login_url='home')
@staff_required
def add_historial_lona(request):
    """Añadir registro de lona. Solo accesible por Staff/Admin."""
    form = HistorialLonaForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            historial = form.save(commit=False)
            historial.creado_por = request.user
            historial.save()
            messages.success(request, "Registro de lona añadido correctamente")
            return redirect('historial_lonas_list')
    return render(request, 'add_historial_lona.html', {'form': form})


@login_required(login_url='home')
@staff_required
def update_historial_lona(request, pk):
    """Editar registro de lona. Solo accesible por Staff/Admin."""
    current_record = HistorialLona.objects.get(id=pk)
    form = HistorialLonaForm(request.POST or None, instance=current_record)
    if form.is_valid():
        form.save()
        messages.success(request, "Registro de lona actualizado correctamente")
        return redirect('historial_lonas_list')
    return render(request, 'update_historial_lona.html', {'form': form})


@login_required(login_url='home')
@staff_required
def delete_historial_lona(request, pk):
    """Eliminar registro de lona. Solo accesible por Staff/Admin."""
    delete_it = HistorialLona.objects.get(id=pk)
    delete_it.delete()
    messages.success(request, "Registro eliminado correctamente")
    return redirect('historial_lonas_list')


@login_required(login_url='home')
def historial_lona_record(request, pk):
    """Ver detalle de registro de lona. Accesible por cualquier usuario autenticado."""
    historial = HistorialLona.objects.get(id=pk)
    return render(request, 'historial_lona_record.html', {'historial': historial})


# =============================================
# PERFIL DE USUARIO
# Cada usuario puede ver su propio perfil
# =============================================

@login_required(login_url='home')
def user_profile(request):
    """Ver perfil del usuario actual. Accesible por cualquier usuario autenticado."""
    # Intentamos obtener el record asociado usando el email del usuario
    user_record = Record.objects.filter(email=request.user.email).first()
    return render(request, 'user_profile.html', {'user_record': user_record})


# =============================================
# GESTIÓN DE USUARIOS (Solo Staff/Admin)
# Listar, Editar, Eliminar usuarios del sistema
# =============================================

@login_required(login_url='home')
@staff_required
def users_list(request):
    """Listar todos los usuarios. Solo accesible por Staff/Admin."""
    usuarios = User.objects.all().order_by('-date_joined')
    return render(request, 'users_list.html', {'usuarios': usuarios})


@login_required(login_url='home')
@staff_required
def update_user(request, pk):
    """Editar un usuario. Solo accesible por Staff/Admin."""
    current_user = User.objects.get(id=pk)
    form = UpdateUserForm(request.POST or None, instance=current_user)
    if form.is_valid():
        form.save()
        messages.success(request, "Usuario actualizado correctamente")
        return redirect('users_list')
    return render(request, 'update_user.html', {'form': form, 'current_user': current_user})


@login_required(login_url='home')
@staff_required
def delete_user(request, pk):
    """Eliminar un usuario. Solo accesible por Staff/Admin.
    No permite que un admin se elimine a sí mismo."""
    if request.user.id == pk:
        messages.error(request, "No puedes eliminar tu propio usuario activo.")
        return redirect('users_list')

    delete_it = User.objects.get(id=pk)
    delete_it.delete()
    messages.success(request, "Usuario eliminado exitosamente")
    return redirect('users_list')
