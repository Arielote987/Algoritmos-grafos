class UnionFind:
    def __init__(self, n):
        self.padre = list(range(n))
        self.rango = [0] * n

    def encontrar(self, x):
        if self.padre[x] != x:
            self.padre[x] = self.encontrar(self.padre[x])
        return self.padre[x]

    def unir(self, x, y):
        raizX = self.encontrar(x)
        raizY = self.encontrar(y)

        if raizX != raizY:
            if self.rango[razX] < self.rango[raizY]:
                self.padre[raizX] = raizY
            elif self.rango[raizX] > self.rango[raizY]:
                self.padre[raizY] = raizX
            else:
                self.padre[raizY] = raizX
                self.rango[raizX] += 1
            return True
        return False


def kruskal(n, aristas):
    aristas.sort(key=lambda x: x[2])
    uf = UnionFind(n)
    mst = []

    for u, v, peso in aristas:
        if uf.unir(u, v):
            mst.append((u, v, peso))

    return mst


aristas = [
    (0, 1, 5),
    (0, 2, 3),
    (1, 2, 2),
    (1, 3, 6),
    (2, 3, 7)
]

print("MST:", kruskal(4, aristas))
