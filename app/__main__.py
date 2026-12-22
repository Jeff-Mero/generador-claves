import sys

from app.generador import generar


def main():
    try:
        longitud = int(sys.argv[1]) if len(sys.argv) > 1 else 12
        print(generar(longitud))
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
