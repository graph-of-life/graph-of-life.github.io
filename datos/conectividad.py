"""Seis parches de cobertura arbórea: ¿cuánto pesa P1 en la conectividad?

Área equivalente conectada (ECA), Saura et al. 2011, doi:10.1016/j.ecolind.2010.06.011
Probabilidad de conectividad, Saura y Pascual-Hortal 2007, doi:10.1016/j.landurbplan.2007.03.005

  ECA = raíz( suma de a_i * a_j * p_ij )

a es el área de cada parche y p_ij la probabilidad de la mejor ruta entre dos parches.
  Cruce sí o no:  p = 1 si la distancia es menor o igual al alcance, y 0 si es mayor.
  Cruce gradual:  p = 0,5 elevado a (distancia / distancia mediana de cruce).

Uso:  python3 conectividad.py     (Python 3, sin librerías)
Lee parches.csv y distancias.csv de esta carpeta y escribe resultados.csv.
"""
import csv, math, os, random

AQUI = os.path.dirname(os.path.abspath(__file__))
lee = lambda f: list(csv.DictReader(open(os.path.join(AQUI, f), encoding="utf-8")))
AREA = {r["parche"]: float(r["area_ha"]) for r in lee("parches.csv")}
DIST = {}
for r in lee("distancias.csv"):
    DIST[r["a"], r["b"]] = DIST[r["b"], r["a"]] = float(r["distancia_m"])


def eca(parches, alcance, gradual=False, reparadas=(), area=AREA, dist=DIST):
    def p0(i, j):
        if i == j or (i, j) in reparadas or (j, i) in reparadas:
            return 1.0
        d = dist[i, j]
        return 0.5 ** (d / alcance) if gradual else float(d <= alcance)
    p = {(i, j): p0(i, j) for i in parches for j in parches}
    for k in parches:                       # mejor ruta pasando por otros parches
        for i in parches:
            for j in parches:
                p[i, j] = max(p[i, j], p[i, k] * p[k, j])
    return math.sqrt(sum(area[i] * area[j] * p[i, j] for i in parches for j in parches))


if __name__ == "__main__":
    todos = list(AREA)
    sin = [k for k in todos if k != "P1"]
    filas = []
    print(f"Área total {sum(AREA.values()):.2f} ha, P1 {AREA['P1']:.2f} ha")
    for gradual in (False, True):
        for d in (50, 100, 155, 250):
            a, b = eca(todos, d, gradual), eca(sin, d, gradual)
            filas.append(["retirar P1", "gradual" if gradual else "si o no", d, f"{a:.2f}", f"{b:.2f}", f"{100*(b/a-1):.1f}"])
    base = eca(sin, 100)
    for i, j in (("P3", "P5"), ("P2", "P6"), ("P2", "P3")):
        b = eca(sin, 100, reparadas=((i, j),))
        filas.append([f"sin P1, unir {i} y {j} a {DIST[i, j]:.0f} m", "si o no", 100, f"{base:.2f}", f"{b:.2f}", f"{100*(b/base-1):.1f}"])
    with open(os.path.join(AQUI, "resultados.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["escenario", "cruce", "distancia_m", "eca_antes_ha", "eca_despues_ha", "cambio_pct"])
        w.writerows(filas)
    for r in filas:
        print(*r, sep=" | ")
    umbral = next(d / 10 for d in range(5000) if abs(eca(sin, d / 10) - sum(AREA[k] for k in sin)) < 1e-9)
    print(f"Sin P1, los otros cinco parches vuelven a formar una sola red desde {umbral} m")
    # Sensibilidad: ruido normal de 10 m en cada distancia y de 10 % en cada área, alcance de 100 m
    random.seed(1)
    v = []
    for _ in range(5000):
        d2 = {}
        for i in todos:
            for j in todos:
                if i < j:
                    d2[i, j] = d2[j, i] = max(0, DIST[i, j] + random.gauss(0, 10))
        a2 = {k: x * max(.2, random.gauss(1, .1)) for k, x in AREA.items()}
        v.append(100 * (eca(sin, 100, area=a2, dist=d2) / eca(todos, 100, area=a2, dist=d2) - 1))
    v.sort()
    print(f"Con ese ruido, el 90 % de 5.000 repeticiones queda entre {v[4750]:.1f} % y {v[250]:.1f} %")
