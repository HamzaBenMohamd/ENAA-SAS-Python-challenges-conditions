def main():
    nombre_1 = int(input("First number : ").strip())
    nombre_2 = int(input("Second number : ").strip())

    if nombre_1 == 0 or nombre_2 == 0:
        print("Produit nul")
    elif (nombre_1 < 0) == (nombre_2 < 0):
        print("Produit positif")
    else:
        print("Produit négatif")

main()
