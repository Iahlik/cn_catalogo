from django.shortcuts import render
from django.http import Http404
from .data import SERIES

def index(request):
    series_list = [
        {'slug': slug, **data, 'imagen_url': f'catalogo/img/{slug}.jpg'}
        for slug, data in SERIES.items()
    ]
    return render(request, 'catalogo/index.html', {'series': series_list})

def serie_detail(request, slug):
    serie = SERIES.get(slug)
    if not serie:
        raise Http404()
    serie['imagen_url'] = f'catalogo/img/{slug}.jpg'
    temporadas = [{'slug': tslug, **tdata} for tslug, tdata in serie['temporadas'].items()]
    return render(request, 'catalogo/serie_detail.html', {'serie': serie, 'slug': slug, 'temporadas': temporadas})

def temporada_detail(request, slug, temp):
    serie = SERIES.get(slug)
    if not serie or temp not in serie['temporadas']:
        raise Http404()
    temporada = serie['temporadas'][temp]
    episodios = [
        {'slug': e['codigo'], **e, 'imagen_url': f'catalogo/img/{e["poster"]}'} 
        for e in temporada['episodios']
    ]
    return render(request, 'catalogo/temporada_detail.html', {
        'serie': serie, 'slug': slug, 'temp_slug': temp, 'temporada': temporada, 'episodios': episodios
    })

def episodio_detail(request, slug, temp, ep):
    serie = SERIES.get(slug)
    if not serie or temp not in serie['temporadas']:
        raise Http404()
    temporada = serie['temporadas'][temp]
    episodio = next((e for e in temporada['episodios'] if e['codigo'] == ep), None)
    if not episodio:
        raise Http404()
    episodio['imagen_url'] = f'catalogo/img/{episodio["poster"]}'
    return render(request, 'catalogo/episodio_detail.html', {
        'serie': serie, 'slug': slug, 'temp_slug': temp, 'temporada': temporada, 'episodio': episodio
    })

def series(request):
    series_list = [
        {'slug': slug, **data, 'imagen_url': f'catalogo/img/{slug}.jpg'}
        for slug, data in SERIES.items()
    ]
    return render(request, 'catalogo/series.html', {'series': series_list})


def buscar(request):
    query = request.GET.get("q", "").lower()
    series = []
    if query:
        series = [
            {'slug': slug, **data, 'imagen_url': f'catalogo/img/{slug}.jpg'}
            for slug, data in SERIES.items()
            if query in data['titulo'].lower()
        ]
    return render(request, 'catalogo/buscar.html', {"query": query, "series": series})
