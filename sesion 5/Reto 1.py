# Consulta de Peliculas Populares usando TMDB API
# The Movie Database - Peliculas mas populares

import requests
import json

print("=" * 80)
print("PELICULAS POPULARES - THE MOVIE DATABASE (TMDB)")
print("=" * 80)
print()

# 1. API Key de TMDB
# IMPORTANTE: Reemplaza 'TU_API_KEY_AQUI' con tu API Key real
API_KEY = "TU_API_KEY_AQUI"

# Nota: Si tienes tu API Key, reemplazala arriba
# Puedes obtener una gratis en: https://www.themoviedb.org/settings/api

# 2. URL base de la API
url_base = "https://api.themoviedb.org/3/movie/popular"

# 3. Configurar parametros de la peticion
parametros = {
    "language": "es-MX",  # Idioma español de Mexico
    "page": 1             # Primera pagina de resultados
}

# 4. Configurar encabezados de la peticion
encabezados = {
    "Authorization": f"Bearer {API_KEY}",
    "accept": "application/json"
}

# Verificar que se haya configurado la API Key
if API_KEY == "TU_API_KEY_AQUI":
    print("=" * 80)
    print("ATENCION: Debes configurar tu API Key de TMDB")
    print("=" * 80)
    print()
    print("Pasos para obtener tu API Key:")
    print("1. Visita: https://www.themoviedb.org/")
    print("2. Crea una cuenta gratuita")
    print("3. Ve a Settings > API")
    print("4. Solicita una API Key")
    print("5. Copia tu API Key y reemplazala en el codigo")
    print()
    print("Ejemplo de como deberia verse:")
    print("API_KEY = 'eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJ...'")
    print()
    print("=" * 80)
    print()
    
    # Codigo de ejemplo con datos simulados para mostrar funcionalidad
    print("EJECUTANDO CON DATOS DE EJEMPLO...")
    print()
    
    # Datos de ejemplo para demostrar funcionalidad
    peliculas_ejemplo = [
        {
            "title": "Deadpool & Wolverine",
            "release_date": "2024-07-24",
            "vote_average": 7.7,
            "vote_count": 5234
        },
        {
            "title": "Venom: El Ultimo Baile",
            "release_date": "2024-10-22",
            "vote_average": 6.8,
            "vote_count": 823
        },
        {
            "title": "Terrifier 3",
            "release_date": "2024-10-09",
            "vote_average": 7.2,
            "vote_count": 1156
        }
    ]
    
    print("PELICULAS DE EJEMPLO:")
    print("-" * 80)
    for i, pelicula in enumerate(peliculas_ejemplo, 1):
        titulo = pelicula['title']
        fecha = pelicula['release_date']
        votacion = pelicula['vote_average']
        
        print(f"Pelicula {i}: {titulo}, Fecha de estreno: {fecha}, Votacion promedio: {votacion}")
    
    print()
    print("Nota: Estos son datos de ejemplo. Configura tu API Key para ver datos reales.")
    print()

else:
    try:
        print("Conectando con la API de TMDB...")
        print()
        
        # Realizar la peticion GET a la API
        respuesta = requests.get(url_base, params=parametros, headers=encabezados)
        
        # Verificar que la peticion fue exitosa
        if respuesta.status_code == 200:
            print("Conexion exitosa!")
            print()
            
            # Convertir respuesta JSON a diccionario Python
            datos = respuesta.json()
            
            # Obtener la lista de peliculas
            peliculas = datos.get('results', [])
            
            if not peliculas:
                print("No se encontraron peliculas.")
            else:
                # 5. Iterar sobre los resultados e imprimir informacion
                print("=" * 80)
                print(f"PELICULAS POPULARES (Pagina {parametros['page']})")
                print("=" * 80)
                print()
                
                for i, pelicula in enumerate(peliculas, 1):
                    titulo = pelicula.get('title', 'Sin titulo')
                    fecha_estreno = pelicula.get('release_date', 'Fecha no disponible')
                    votacion_promedio = pelicula.get('vote_average', 0)
                    
                    print(f"Pelicula {i}: {titulo}, Fecha de estreno: {fecha_estreno}, Votacion promedio: {votacion_promedio}")
                
                print()
                print(f"Total de peliculas obtenidas: {len(peliculas)}")
                print()
                
                # ========================================
                # DESAFIO ADICIONAL - PELICULA CON MAS VOTOS
                # ========================================
                
                print("=" * 80)
                print("DESAFIO ADICIONAL - ANALISIS DE PELICULAS")
                print("=" * 80)
                print()
                
                # Encontrar pelicula con mas votos
                pelicula_mas_votos = max(peliculas, key=lambda p: p.get('vote_count', 0))
                
                print("1. PELICULA CON MAS VOTOS")
                print("-" * 80)
                print(f"Titulo: {pelicula_mas_votos.get('title')}")
                print(f"Fecha de estreno: {pelicula_mas_votos.get('release_date')}")
                print(f"Votacion promedio: {pelicula_mas_votos.get('vote_average')}")
                print(f"Cantidad de votos: {pelicula_mas_votos.get('vote_count')}")
                print(f"Popularidad: {pelicula_mas_votos.get('popularity')}")
                print()
                
                # Pelicula mejor calificada
                pelicula_mejor_calificada = max(peliculas, key=lambda p: p.get('vote_average', 0))
                
                print("2. PELICULA MEJOR CALIFICADA")
                print("-" * 80)
                print(f"Titulo: {pelicula_mejor_calificada.get('title')}")
                print(f"Fecha de estreno: {pelicula_mejor_calificada.get('release_date')}")
                print(f"Votacion promedio: {pelicula_mejor_calificada.get('vote_average')}")
                print(f"Cantidad de votos: {pelicula_mejor_calificada.get('vote_count')}")
                print()
                
                # Top 5 peliculas por votacion
                peliculas_ordenadas = sorted(peliculas, key=lambda p: p.get('vote_average', 0), reverse=True)
                
                print("3. TOP 5 PELICULAS POR CALIFICACION")
                print("-" * 80)
                for i, pelicula in enumerate(peliculas_ordenadas[:5], 1):
                    print(f"{i}. {pelicula.get('title')} - Calificacion: {pelicula.get('vote_average')}")
                print()
                
                # Estadisticas generales
                print("4. ESTADISTICAS GENERALES")
                print("-" * 80)
                
                votos_totales = sum(p.get('vote_count', 0) for p in peliculas)
                promedio_votos = votos_totales / len(peliculas)
                promedio_calificacion = sum(p.get('vote_average', 0) for p in peliculas) / len(peliculas)
                
                print(f"Total de votos: {votos_totales:,}")
                print(f"Promedio de votos por pelicula: {promedio_votos:.2f}")
                print(f"Calificacion promedio general: {promedio_calificacion:.2f}")
                print()
                
                # Filtrar peliculas por calificacion
                peliculas_alta_calificacion = [p for p in peliculas if p.get('vote_average', 0) >= 7.0]
                
                print("5. PELICULAS CON ALTA CALIFICACION (>= 7.0)")
                print("-" * 80)
                print(f"Cantidad: {len(peliculas_alta_calificacion)} de {len(peliculas)}")
                for pelicula in peliculas_alta_calificacion:
                    print(f"  - {pelicula.get('title')}: {pelicula.get('vote_average')}")
                print()
                
                # Informacion adicional de la respuesta
                print("6. INFORMACION DE LA PAGINA")
                print("-" * 80)
                print(f"Pagina actual: {datos.get('page')}")
                print(f"Total de paginas: {datos.get('total_pages')}")
                print(f"Total de resultados: {datos.get('total_results')}")
                print()
        
        elif respuesta.status_code == 401:
            print("ERROR 401: No autorizado")
            print("Verifica que tu API Key sea correcta y este activa.")
            print()
        
        elif respuesta.status_code == 404:
            print("ERROR 404: Recurso no encontrado")
            print("Verifica la URL de la API.")
            print()
        
        else:
            print(f"Error en la peticion: Status code {respuesta.status_code}")
            print(f"Mensaje: {respuesta.text}")
            print()
    
    except requests.exceptions.RequestException as e:
        print("Error de conexion:")
        print(f"  {e}")
        print()
        print("Verifica tu conexion a internet y que la URL sea correcta.")
        print()
    
    except Exception as e:
        print(f"Error inesperado: {e}")
        print()

print("=" * 80)
print("CONSULTA FINALIZADA")
print("=" * 80)

# Funcion adicional para obtener peliculas de multiples paginas
def obtener_peliculas_multiples_paginas(num_paginas=3):
    """
    Obtiene peliculas de multiples paginas
    
    Args:
        num_paginas: Numero de paginas a consultar
    
    Returns:
        Lista con todas las peliculas obtenidas
    """
    if API_KEY == "TU_API_KEY_AQUI":
        print("Configura tu API Key para usar esta funcion.")
        return []
    
    todas_peliculas = []
    
    print()
    print("=" * 80)
    print(f"OBTENIENDO PELICULAS DE {num_paginas} PAGINAS")
    print("=" * 80)
    print()
    
    for pagina in range(1, num_paginas + 1):
        try:
            params = {
                "language": "es-MX",
                "page": pagina
            }
            
            headers = {
                "Authorization": f"Bearer {API_KEY}",
                "accept": "application/json"
            }
            
            respuesta = requests.get(url_base, params=params, headers=headers)
            
            if respuesta.status_code == 200:
                datos = respuesta.json()
                peliculas = datos.get('results', [])
                todas_peliculas.extend(peliculas)
                print(f"Pagina {pagina}: {len(peliculas)} peliculas obtenidas")
            else:
                print(f"Error en pagina {pagina}: Status {respuesta.status_code}")
        
        except Exception as e:
            print(f"Error obteniendo pagina {pagina}: {e}")
    
    print()
    print(f"Total de peliculas obtenidas: {len(todas_peliculas)}")
    print()
    
    return todas_peliculas

# Descomentar para obtener peliculas de multiples paginas
# todas_las_peliculas = obtener_peliculas_multiples_paginas(3)