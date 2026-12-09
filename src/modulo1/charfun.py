import unicodedata


def _quitar_tildes(cadena):
    """
    Elimina tildes, diéresis y otros signos diacríticos de una cadena.
    La 'ñ' se conserva porque es una letra distinta de la 'n'.
    """
    resultado = []
    for char in cadena:
        if char in ("ñ", "Ñ"):
            resultado.append(char)
            continue
        # NFD separa la letra base de su signo diacrítico (á -> a + ´)
        descompuesto = unicodedata.normalize("NFD", char)
        # Se descartan los signos combinados (categoría Unicode "Mn")
        resultado.extend(c for c in descompuesto
                         if unicodedata.category(c) != "Mn")
    return "".join(resultado)


def esPalindromo(cadena):
    """
    Función que verifica si una cadena es palíndroma.
    Ignora espacios, puntuación, mayúsculas, tildes y diéresis.

    Parámetros:
        cadena (str): texto a analizar.
    Devuelve:
        bool: True si es palíndroma, False en caso contrario.
              Una cadena sin ningún carácter alfanumérico (vacía,
              solo espacios o solo signos) se considera NO palíndroma.
    Lanza:
        TypeError: si 'cadena' no es de tipo str.
    """
    if not isinstance(cadena, str):
        raise TypeError("esPalindromo solo acepta cadenas de texto (str)")

    # Quitar tildes, pasar a minúsculas (casefold) y conservar solo
    # letras y números
    cadena_limpia = "".join(
        char.casefold()
        for char in _quitar_tildes(cadena)
        if char.isalnum()
    )

    # Sin contenido analizable no hay palíndromo
    if not cadena_limpia:
        return False

    # Comparar la cadena limpia con su reverso
    return cadena_limpia == cadena_limpia[::-1]


def main():
    """Bucle principal: pregunta al usuario hasta que escriba 'salir'."""
    while True:
        frase = input("Introduce una frase (o escribe 'salir' para terminar): ")
        if frase.strip().lower() == "salir":
            print("Programa finalizado.")
            break

        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")


if __name__ == "__main__":
    main()
