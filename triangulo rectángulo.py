def print_triangulo(filas):
    for i in range(1, filas + 1):
        print("4", end="")

        if i > 1:
            if i == filas:
                for _ in range(1, i):
                    print(" 4", end="")
            else:
                for _ in range(1, i - 1):
                    print("  ", end="")
                print("  4", end="")
        print()


num_filas = 5
print_triangulo(num_filas)
