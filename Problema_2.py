
gramatica = {
    "S'": [["S"]],
    "S": [["(", "S", ")"], []]
}


def mostrar_item(item):
    izquierda, derecha, punto = item

    derecha = list(derecha)
    derecha.insert(punto, "·")

    if len(item[1]) == 0:
        return f"{izquierda} -> ·"

    return f"{izquierda} -> {' '.join(derecha)}"


def cerradura(items_iniciales, gramatica):
    conjunto = set(items_iniciales)
    agregados = []

    cambio = True
    while cambio:
        cambio = False

        for item in list(conjunto):
            izquierda, derecha, punto = item

            # Si el punto no está al final
            if punto < len(derecha):
                simbolo = derecha[punto]

                # Si el símbolo después del punto es no terminal
                if simbolo in gramatica:
                    for produccion in gramatica[simbolo]:
                        nuevo_item = (simbolo, tuple(produccion), 0)

                        if nuevo_item not in conjunto:
                            conjunto.add(nuevo_item)
                            agregados.append(nuevo_item)
                            cambio = True

    return conjunto, agregados


def probar(nombre, items_iniciales):
    print("\n" + "=" * 50)
    print(nombre)
    print("=" * 50)

    print("\nÍtem inicial:")
    for item in items_iniciales:
        print(mostrar_item(item))

    resultado, agregados = cerradura(items_iniciales, gramatica)

    print("\nÍtems agregados durante la cerradura:")
    if len(agregados) == 0:
        print("No se agregó ningún ítem nuevo.")
    else:
        for item in agregados:
            print(mostrar_item(item))

    print("\nCerradura completa:")
    for item in resultado:
        print(mostrar_item(item))


def main():
    # Prueba 1: ítem inicial normal
    prueba1 = {
        ("S'", ("S",), 0)
    }

    # Prueba 2: punto en otra posición
    prueba2 = {
        ("S", ("(", "S", ")"), 1)
    }

    probar("PRUEBA 1: S' -> · S", prueba1)
    probar("PRUEBA 2: S -> ( · S )", prueba2)


if __name__ == "__main__":
    main()