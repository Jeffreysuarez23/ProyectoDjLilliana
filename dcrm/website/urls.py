from django.urls import path
# pyrefly: ignore [missing-import]
from . import views  # Importa el archivo views.py de la misma carpeta

urlpatterns = [  # type: ignore
    path('', views.home, name='home'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('registrar/', views.register_user, name='register'),
    path('perfil/', views.user_profile, name='user_profile'),
    path('usuarios/', views.users_list, name='users_list'),
    path('update_user/<int:pk>', views.update_user, name='update_user'),
    path('delete_user/<int:pk>', views.delete_user, name='delete_user'),
    path('add_record/', views.add_record, name='add_record'),
    path('record/<int:pk>', views.customer_record, name='record'),
    path('delete_record/<int:pk>', views.delete_record, name='delete_record'),
    path('update_record/<int:pk>', views.update_record, name='update_record'),

    # Historial Lonas URLs
    path('historial_lonas/', views.historial_lonas_list, name='historial_lonas_list'),
    path('add_historial_lona/', views.add_historial_lona, name='add_historial_lona'),
    path('historial_lona/<int:pk>', views.historial_lona_record, name='historial_lona_record'),
    path('update_historial_lona/<int:pk>', views.update_historial_lona, name='update_historial_lona'),
    path('delete_historial_lona/<int:pk>', views.delete_historial_lona, name='delete_historial_lona'),
]