def simular_competencia(rounds):
    #primero, podemos armar una especie de registro con la informacion acumulada de cada jugador

    jugadores = {}
    for ronda in rounds:
        for nombre in ronda['scores']:
            if nombre not in jugadores:
                jugadores[nombre] = {'puntaje_total': 0, 'rondas_ganadas': 0, 'mejor_ronda': 0}

    #ahora tenemos que recorrer cada ronda para recolectar la informacion de cada jugador

    for i, ronda in enumerate(rounds, start=1):
        print(f'\nRonda {i} - {ronda['theme']}:')
        
        puntajes_rondas = {}

        #aca calculamos los puntajes de cada jugador por ronda

        for nombre, jueces in ronda['scores'].items():
            puntos = sum(jueces.values())
            puntajes_rondas[nombre] = puntos

            #aca actualizamos el puntaje total en el registro de los jugadores
            jugadores[nombre]['puntaje_total'] += puntos

            #aca actualizamos la mejor ronda de cada jugador
            if puntos > jugadores[nombre]['mejor_ronda']:
                jugadores[nombre]['mejor_ronda'] = puntos
            
        
        #aca determinamos el ganador de la ronda
        ganador = max(puntajes_rondas, key=puntajes_rondas.get)  # type: ignore
        jugadores[ganador]['rondas_ganadas'] += 1
        print(f'Ganador: {ganador} ({puntajes_rondas[ganador]} puntos.)')
    
        #aca mostramos la tabla parcial
        print('Tabla Parcial: ')
        for nombre, datos in jugadores.items():
            print(nombre, '-', datos['puntaje_total'], 'puntos')


    #y por ultimo, imprimimos la tabla final con los datos de cada jugador


    print('\nTabla final:\n')

    tabla = []

    for nombre, datos in jugadores.items():
        promedio = datos['puntaje_total'] / len(rounds)
        tabla.append({
            'nombre': nombre,
            'puntaje total': datos['puntaje_total'],
            'rondas ganadas' : datos['rondas_ganadas'],
            'mejor ronda' : datos['mejor_ronda'],
            'promedio' : round(promedio, 1)

        })

    #por comodidad, ordenamos la tabla por orden descendente

    tabla.sort(key=lambda x: x['puntaje total'], reverse=True)

    print('Cocinero  |  Puntaje  | Rondas Ganadas  | Mejor Ronda  | Puntaje Promedio')
    print('-' * 75)
    for r in tabla:
        print(f'{r['nombre']}   |   {r['puntaje total']}    |   {r['rondas ganadas']}   |   {r['mejor ronda']}   |   {r['promedio']}')
    print('-' * 75)