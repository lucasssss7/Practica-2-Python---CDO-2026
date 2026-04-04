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

    return jugadores