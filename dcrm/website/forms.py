# dcrm/website/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.validators import RegexValidator


# pyrefly: ignore [missing-import]
from .models import Record, HistorialLona


# =============================================
# Validadores Regex reutilizables
# Cada uno define un patrón de expresión regular y un mensaje de error.
# =============================================

regex_nombre = RegexValidator(
    regex=r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]{2,50}$',
    message='Solo se permiten letras y espacios (2-50 caracteres).'
)

regex_email = RegexValidator(
    regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
    message='Ingrese un correo electrónico válido (ej: usuario@dominio.com).'
)

regex_telefono = RegexValidator(
    regex=r'^[0-9]{7,15}$',
    message='El teléfono debe contener entre 7 y 15 dígitos numéricos.'
)

regex_codigo_postal = RegexValidator(
    regex=r'^[0-9]{4,6}$',
    message='El código postal debe contener entre 4 y 6 dígitos numéricos.'
)

regex_direccion = RegexValidator(
    regex=r'^[a-zA-Z0-9áéíóúÁÉÍÓÚñÑüÜ\s\.\-\#\,\/]{3,100}$',
    message='La dirección debe tener entre 3 y 100 caracteres (letras, números, #, -, ., /).'
)

regex_ciudad_estado = RegexValidator(
    regex=r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s\.\-]{2,50}$',
    message='Solo se permiten letras, espacios, puntos y guiones (2-50 caracteres).'
)

regex_username = RegexValidator(
    regex=r'^[a-zA-Z0-9_@.\+\-]{3,150}$',
    message='El usuario debe tener entre 3 y 150 caracteres: letras, dígitos y @/./+/-/_.'
)

regex_talla = RegexValidator(
    regex=r'^[a-zA-Z0-9\-]{1,10}$',
    message='La talla debe contener entre 1 y 10 caracteres alfanuméricos.'
)


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(
        label="",
        validators=[regex_email],
        widget=forms.EmailInput(attrs={
            "placeholder": "Correo electronico",
            "data-pattern": r'^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$',
            "data-regex-msg": "Ingrese un correo válido (ej: usuario@dominio.com)"
        })
    )
    first_name = forms.CharField(
        label="",
        validators=[regex_nombre],
        widget=forms.TextInput(attrs={
            "placeholder": "Nombre",
            "data-pattern": r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]{2,50}$',
            "data-regex-msg": "Solo letras y espacios (2-50 caracteres)"
        })
    )
    last_name = forms.CharField(
        label="",
        validators=[regex_nombre],
        widget=forms.TextInput(attrs={
            "placeholder": "Apellido",
            "data-pattern": r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]{2,50}$',
            "data-regex-msg": "Solo letras y espacios (2-50 caracteres)"
        })
    )
    phone = forms.CharField(
        label="",
        required=False,
        validators=[regex_telefono],
        widget=forms.TextInput(attrs={
            "placeholder": "Teléfono", "class": "form-control",
            "data-pattern": r'^[0-9]{7,15}$',
            "data-regex-msg": "Solo dígitos (7-15 caracteres)"
        })
    )
    address = forms.CharField(
        label="",
        required=False,
        validators=[regex_direccion],
        widget=forms.TextInput(attrs={
            "placeholder": "Dirección", "class": "form-control",
            "data-pattern": r'^[a-zA-Z0-9áéíóúÁÉÍÓÚñÑüÜ\s.\-#,/]{3,100}$',
            "data-regex-msg": "Dirección válida (3-100 caracteres)"
        })
    )
    city = forms.CharField(
        label="",
        required=False,
        validators=[regex_ciudad_estado],
        widget=forms.TextInput(attrs={
            "placeholder": "Ciudad", "class": "form-control",
            "data-pattern": r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s.\-]{2,50}$',
            "data-regex-msg": "Solo letras y espacios (2-50 caracteres)"
        })
    )
    state = forms.CharField(
        label="",
        required=False,
        validators=[regex_ciudad_estado],
        widget=forms.TextInput(attrs={
            "placeholder": "Estado", "class": "form-control",
            "data-pattern": r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s.\-]{2,50}$',
            "data-regex-msg": "Solo letras y espacios (2-50 caracteres)"
        })
    )
    zip_code = forms.CharField(
        label="",
        required=False,
        validators=[regex_codigo_postal],
        widget=forms.TextInput(attrs={
            "placeholder": "Código Postal", "class": "form-control",
            "data-pattern": r'^[0-9]{4,6}$',
            "data-regex-msg": "Solo dígitos (4-6 caracteres)"
        })
    )


    class Meta:
        model = User
        fields = ["username", "email", "first_name", "last_name", "password1", "password2"]


    def __init__(self, *args, **kwargs):
        super(UserRegisterForm, self).__init__(*args, **kwargs)

        self.fields["username"].widget.attrs["class"] = "form-control"
        self.fields["username"].widget.attrs["placeholder"] = "Nombre de usuario"
        self.fields["username"].widget.attrs["data-pattern"] = r'^[a-zA-Z0-9_@.\+\-]{3,150}$'
        self.fields["username"].widget.attrs["data-regex-msg"] = "3-150 caracteres: letras, dígitos y @/./+/-/_"
        self.fields["username"].label = ""
        self.fields["username"].validators.append(regex_username)
        self.fields["username"].help_text = (
            '<span class="form-text text-muted">Requerido. 150 caracteres o menos. '
            "Letras, digitos y @/./+/-/_ solamente.</span>"
        )

        self.fields["password1"].widget.attrs["class"] = "form-control"
        self.fields["password1"].widget.attrs["placeholder"] = "Contrasena"
        self.fields["password1"].widget.attrs["data-pattern"] = r'^(?=.*[A-Za-z])(?=.*\d).{8,}$'
        self.fields["password1"].widget.attrs["data-regex-msg"] = "Mínimo 8 caracteres, al menos una letra y un número"
        self.fields["password1"].label = ""
        self.fields["password1"].help_text = (
            '<ul class="form-text text-muted">'
            "<li>Tu contrasena no puede ser demasiado similar a tu otra informacion personal.</li>"
            "<li>Tu contrasena debe contener al menos 8 caracteres.</li>"
            "<li>Tu contrasena no puede ser una contrasena comun.</li>"
            "<li>Tu contrasena no puede ser completamente numerica.</li>"
            "</ul>"
        )

        self.fields["password2"].widget.attrs["class"] = "form-control"
        self.fields["password2"].widget.attrs["placeholder"] = "Confirmar contrasena"
        self.fields["password2"].label = ""
        self.fields["password2"].help_text = (
            '<span class="form-text text-muted">Requerido. Debe coincidir con la contrasena anterior.</span>'
        )


class RecordForm(forms.ModelForm):
    first_name = forms.CharField(
        label="",
        validators=[regex_nombre],
        widget=forms.TextInput(attrs={
            "placeholder": "Nombre", "class": "form-control",
            "data-pattern": r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]{2,50}$',
            "data-regex-msg": "Solo letras y espacios (2-50 caracteres)"
        })
    )
    last_name = forms.CharField(
        label="",
        validators=[regex_nombre],
        widget=forms.TextInput(attrs={
            "placeholder": "Apellido", "class": "form-control",
            "data-pattern": r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]{2,50}$',
            "data-regex-msg": "Solo letras y espacios (2-50 caracteres)"
        })
    )
    email = forms.EmailField(
        label="",
        validators=[regex_email],
        widget=forms.EmailInput(attrs={
            "placeholder": "Email", "class": "form-control",
            "data-pattern": r'^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$',
            "data-regex-msg": "Ingrese un correo válido"
        })
    )
    phone_number = forms.CharField(
        label="",
        validators=[regex_telefono],
        widget=forms.TextInput(attrs={
            "placeholder": "Telefono", "class": "form-control",
            "data-pattern": r'^[0-9]{7,15}$',
            "data-regex-msg": "Solo dígitos (7-15 caracteres)"
        }),
    )
    address = forms.CharField(
        label="",
        validators=[regex_direccion],
        widget=forms.TextInput(attrs={
            "placeholder": "Direccion", "class": "form-control",
            "data-pattern": r'^[a-zA-Z0-9áéíóúÁÉÍÓÚñÑüÜ\s.\-#,/]{3,100}$',
            "data-regex-msg": "Dirección válida (3-100 caracteres)"
        })
    )
    city = forms.CharField(
        label="",
        validators=[regex_ciudad_estado],
        widget=forms.TextInput(attrs={
            "placeholder": "Ciudad", "class": "form-control",
            "data-pattern": r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s.\-]{2,50}$',
            "data-regex-msg": "Solo letras y espacios"
        })
    )
    state = forms.CharField(
        label="",
        validators=[regex_ciudad_estado],
        widget=forms.TextInput(attrs={
            "placeholder": "Estado", "class": "form-control",
            "data-pattern": r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s.\-]{2,50}$',
            "data-regex-msg": "Solo letras y espacios"
        })
    )
    zip_code = forms.CharField(
        label="",
        validators=[regex_codigo_postal],
        widget=forms.TextInput(attrs={
            "placeholder": "Codigo Postal", "class": "form-control",
            "data-pattern": r'^[0-9]{4,6}$',
            "data-regex-msg": "Solo dígitos (4-6 caracteres)"
        }),
    )

    class Meta:
        model = Record
        fields = ["first_name", "last_name", "email", "phone_number", "address", "city", "state", "zip_code"]


class HistorialLonaForm(forms.ModelForm):
    lona_id = forms.IntegerField(label="", widget=forms.NumberInput(attrs={"placeholder": "ID de Lona", "class": "form-control"}))
    orden_item_id = forms.IntegerField(label="", widget=forms.NumberInput(attrs={"placeholder": "ID Orden Item (Opcional)", "class": "form-control"}), required=False)
    accion = forms.ChoiceField(label="", choices=HistorialLona.ACCION_CHOICES, widget=forms.Select(attrs={"class": "form-control"}))
    talla = forms.CharField(
        label="",
        required=False,
        validators=[regex_talla],
        widget=forms.TextInput(attrs={
            "placeholder": "Talla", "class": "form-control",
            "data-pattern": r'^[a-zA-Z0-9\-]{1,10}$',
            "data-regex-msg": "Alfanumérico (1-10 caracteres)"
        })
    )
    cantidad_cambio = forms.IntegerField(label="", widget=forms.NumberInput(attrs={"placeholder": "Cantidad Cambio", "class": "form-control"}), required=False)
    cantidad_restante = forms.IntegerField(label="", widget=forms.NumberInput(attrs={"placeholder": "Cantidad Restante", "class": "form-control"}), required=False)
    notas = forms.CharField(label="", widget=forms.Textarea(attrs={"placeholder": "Notas", "class": "form-control", "rows": 3}), required=False)

    class Meta:
        model = HistorialLona
        fields = ["lona_id", "orden_item_id", "accion", "talla", "cantidad_cambio", "cantidad_restante", "notas"]


class UpdateUserForm(forms.ModelForm):
    first_name = forms.CharField(
        label="",
        validators=[regex_nombre],
        widget=forms.TextInput(attrs={
            "placeholder": "Nombre", "class": "form-control",
            "data-pattern": r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]{2,50}$',
            "data-regex-msg": "Solo letras y espacios (2-50 caracteres)"
        })
    )
    last_name = forms.CharField(
        label="",
        validators=[regex_nombre],
        widget=forms.TextInput(attrs={
            "placeholder": "Apellido", "class": "form-control",
            "data-pattern": r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]{2,50}$',
            "data-regex-msg": "Solo letras y espacios (2-50 caracteres)"
        })
    )
    email = forms.EmailField(
        label="",
        validators=[regex_email],
        widget=forms.EmailInput(attrs={
            "placeholder": "Email", "class": "form-control",
            "data-pattern": r'^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$',
            "data-regex-msg": "Ingrese un correo válido"
        })
    )
    is_active = forms.BooleanField(label="Usuario Activo", required=False, widget=forms.CheckboxInput(attrs={"class": "form-check-input"}))
    is_staff = forms.BooleanField(label="Es Staff / Admin", required=False, widget=forms.CheckboxInput(attrs={"class": "form-check-input"}))

    class Meta:
        model = User
        fields = ["first_name", "last_name", "email", "is_active", "is_staff"]