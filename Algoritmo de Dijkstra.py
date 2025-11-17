import heapq

def dijkstra(grafo, origen):
    dist = {nodo: float('inf') for nodo in grafo}
    dist[origen] = 0
    prioridad = [(0, origen)]

    while prioridad:
        distancia_actual, nodo = heapq.heappop(prioridad)

        if distancia_actual > dist[nodo]:
            continue

        for vecino, peso in grafo[nodo].items():
            nueva = distancia_actual + peso
            if nueva < dist[vecino]:
                dist[vecino] = nueva
                heapq.heappush(prioridad, (nueva, vecino))

    return dist



grafo = {
    'A': {'B': 5, 'C': 2},
    'B': {'D': 4},
    'C': {'B': 1, 'D': 7},
    'D': {}
}

print("Distancias:", dijkstra(grafo, 'A'))
