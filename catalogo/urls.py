from django.urls import path
from . import views

app_name = "catalogo"

urlpatterns = [
    path('', views.index, name='index'),

    # Navegación general
    path('series/', views.series, name='series'),
    path('buscar/', views.buscar, name='buscar'),

    # Detalles específicos
    path('serie/<slug:slug>/', views.serie_detail, name='serie_detail'),
    path('serie/<slug:slug>/temporada/<slug:temp>/', views.temporada_detail, name='temporada_detail'),
    path('serie/<slug:slug>/temporada/<slug:temp>/episodio/<slug:ep>/', views.episodio_detail, name='episodio_detail'),
]
