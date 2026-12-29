import sys

def main():
    prix = float(input("Prix au compteur : "))
    hour = float(input("Heure (0 à 23) : "))

    if hour > 23 or hour < 0:
        print("enter a valid hour (0 à 23)")
        sys.exit(1)

    if prix < 0:
        print("enter a valid price")
        sys.exit(1)

    if (20 <= hour < 24) or (0 <= hour < 6):
        print(f"À payer : {prix * 1.5:.2f}")
    else:
        print("À payer :", prix)

main()
