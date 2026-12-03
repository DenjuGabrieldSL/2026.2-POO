from figura3d import Figura3D, Esfera, Cubo

figuras = [Esfera(2), Cubo(3)]

for f in figuras:
    print(f)
    print(f"Volume: {f.get_volume():.2f}")
    print()

# Prova de que a classe é abstrata: não pode ser instanciada
try:
    Figura3D()
except TypeError as erro:
    print("Figura3D é abstrata e não pode ser instanciada.")