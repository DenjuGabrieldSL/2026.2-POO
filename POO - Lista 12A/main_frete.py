from frete import Frete, FreteExpresso

fretes = [Frete(100, 50), FreteExpresso(100, 50, 2000)]

for f in fretes:
    print(f)
    print(f"Valor do frete: R$ {f.valor_frete():.2f}")
    print()