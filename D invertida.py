def triangulo_equilatero_ladeado():

    ancho_max = 6

    def lineas(i):

        lado_derecho = ancho_max - 1

        lado_izquierdo = ancho_max - i

        linea = ""
        for j in range(ancho_max):

            if j == lado_izquierdo:
                linea += "*"
            elif j == lado_derecho:
                linea += "*"
            else:
                linea += " "

        return linea

    for i in range(1, ancho_max + 1):
        print(lineas(i))

    for i in range(ancho_max - 1, 0, -1):
        print(lineas(i))


triangulo_equilatero_ladeado()
