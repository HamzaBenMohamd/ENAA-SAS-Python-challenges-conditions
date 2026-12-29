import sys

def main():
    volume = int(input("Volume en m³ : ").strip())
    if volume < 0:
        print("Enter a valid number")
        sys.exit(1)

    result = 0
    if volume <= 6:
        result = volume * 2
    elif volume <= 20:
        result = 6 * 2 + (volume - 6) * 5
    else:
        result = 6 * 2 + 14 * 5 + (volume - 20) * 8

    print(f"À payer : {result:.2f} DH")

main()
