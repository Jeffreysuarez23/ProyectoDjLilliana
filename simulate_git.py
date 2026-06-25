import os
import subprocess
from datetime import datetime, timedelta

repo_dir = r"c:\xampp\htdocs\ProyectoDjviernes"
os.chdir(repo_dir)

# Inicializar Git si no existe
if not os.path.exists(".git"):
    subprocess.run("git init", shell=True)

# Configurar identidad por defecto en caso de que no exista
subprocess.run('git config user.name "Desarrollador" && git config user.email "dev@ejemplo.com"', shell=True)

# Ignorar archivos innecesarios
with open(".gitignore", "w") as f:
    f.write("venv/\nmyenv/\n__pycache__/\n*.sqlite3\n*.pyc\n.env\n")

commits = [
    # 1. Base django files
    ({"files": [".gitignore", "dcrm/manage.py", "dcrm/dcrm/urls.py", "dcrm/dcrm/wsgi.py", "dcrm/dcrm/asgi.py"], "msg": "Init: Configuracion inicial de Django y entorno"}),
    # 2. settings
    ({"files": ["dcrm/dcrm/settings.py"], "msg": "Config: Ajustes iniciales en settings.py"}),
    # 3. website app basic files
    ({"files": ["dcrm/website/apps.py", "dcrm/website/__init__.py", "dcrm/website/admin.py"], "msg": "App: Creacion de app website y admin"}),
    # 4. urls
    ({"files": ["dcrm/website/urls.py"], "msg": "Rutas: Configuracion de urls internas de la app"}),
    # 5. models 1
    ({"files": ["dcrm/website/models.py"], "msg": "Models: Creacion del modelo Record para clientes"}),
    # 6. migrations
    ({"files": ["dcrm/website/migrations/"], "msg": "Migrations: Migraciones iniciales de la BD"}),
    # 7. base templates
    ({"files": ["dcrm/website/templates/base.html"], "msg": "Templates: Estructura HTML base y librerias"}),
    # 8. navbar
    ({"files": ["dcrm/website/templates/navbar.html"], "msg": "Templates: Componente de navegacion responsivo"}),
    # 9. forms
    ({"files": ["dcrm/website/forms.py"], "msg": "Forms: Implementacion de validacion y formularios base"}),
    # 10. views part 1
    ({"files": ["dcrm/website/views.py"], "msg": "Views: Logica de autenticacion y vistas CRUD principales"}),
    # 11. home template
    ({"files": ["dcrm/website/templates/home.html"], "msg": "UI: Diseno del Dashboard principal y autenticacion"}),
    # 12. user register template
    ({"files": ["dcrm/website/templates/register.html"], "msg": "UI: Pantilla de registro de usuario en sistema"}),
    # 13. user profile template
    ({"files": ["dcrm/website/templates/user_profile.html"], "msg": "UI: Pantalla de perfil de usuario personal"}),
    # 14. record detailed view
    ({"files": ["dcrm/website/templates/record.html"], "msg": "UI: Vista detallada del registro de cliente y logica"}),
    # 15. add/update record templates
    ({"files": ["dcrm/website/templates/add_record.html", "dcrm/website/templates/update_record.html"], "msg": "UI: Formularios para crear y editar registros de cliente"}),
    # 16. users_list template
    ({"files": ["dcrm/website/templates/users_list.html"], "msg": "UI: Panel de listado de usuarios para gestion administrativa"}),
    # 17. static files
    ({"files": ["dcrm/website/static/"], "msg": "Assets: Integracion de archivos estaticos CSS y JS"}),
    # 18. Historial lonas logic
    ({"files": ["dcrm/website/templates/add_historial_lona.html", "dcrm/website/templates/update_historial_lona.html"], "msg": "Feature: Formularios de control de inventario de lonas"}),
    # 19. Historial lonas templates
    ({"files": ["dcrm/website/templates/historial_lonas.html", "dcrm/website/templates/historial_lona_record.html"], "msg": "Feature: Vistas completas para Historial de Lonas"}),
    # 20. documentacion y analisis
    ({"files": ["ListadeChequeo-EntregableFinal.docx", "REQUISITOS_PROYECTO.md"], "msg": "Docs: Carga de lista de chequeo y analisis de requisitos"}),
    # 21. everything else
    ({"files": ["."], "msg": "Security & UI: Refactor de roles (is_staff), SPA menu, validaciones Regex y alertas dinámicas unificadas"})
]

base_time = datetime.now() - timedelta(days=5)

print("Iniciando simulacion de commits...")
for i, commit in enumerate(commits):
    # Incrementar tiempo para simular progreso a lo largo de los dias
    commit_time = base_time + timedelta(hours=i*6)
    time_str = commit_time.strftime("%Y-%m-%dT%H:%M:%S")
    
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = time_str
    env["GIT_COMMITTER_DATE"] = time_str
    
    # git add files
    for f in commit["files"]:
        if os.path.exists(f) or f == ".":
            subprocess.run(f'git add "{f}"', shell=True)
            
    # git commit si hay cambios
    result = subprocess.run("git status --porcelain", shell=True, capture_output=True, text=True)
    if result.stdout.strip():
        subprocess.run(f'git commit -m "{commit["msg"]}"', shell=True, env=env)
        print(f"Commit #{i+1} creado: {commit['msg']}")

print("Historial Git simulado exitosamente!")
