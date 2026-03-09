
# urls app concecionario
from django.urls import path

from concesionario import views
from concesionario.views import index


urlpatterns = [
    path('', views.index, name='index'),
    path('lista_coches/', views.lista_coches, name='lista_coches'),

]
