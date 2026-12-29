import sys
def main():
    degree = float(input("Note sur 20 : ").strip())
    
    if degree > 20 or degree < 0:
        print("Note invalide")
        sys.exit(1)

    if degree >= 16:
        print("Très bien")
    elif degree >= 14:
        print("bien")
    elif degree >= 12:
        print("Assez bien")
    elif degree >= 10:
        print("Passable")
    else:
        print("Non admis")

main()
