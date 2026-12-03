from retangulo import Retangulo, Quadrado

figuras = [Retangulo(4, 3), Quadrado(5)]

for f in figuras:
    print(f)
    print(f"Área: {f.calc_area():.2f}")
    print(f"Diagonal: {f.calc_diagonal():.2f}")
    print()