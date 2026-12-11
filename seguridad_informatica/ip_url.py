
import socket
import sys
import argparse


def obtener_ip_url(url):
    try:
        ip = socket.gethostbyname(url)
        print(f"\nLa dirección IP de {url} es: {ip}")

    except socket.gaierror:
        print(f"\nNo se pudo obtener la dirección IP para {url}.")


def main():

    while True:

        url = input("\nIngrese la URL que desea analizar: ")

        if url.strip():
            obtener_ip_url(url.strip())
        else:
            print("Debe ingresar una URL válida.")

        # Preguntar si desea realizar otra consulta
        respuesta = input("\n¿Desea consultar otra URL? (S/N): ").upper()

        if respuesta != "S":
            print("\nRegresando al menú principal...")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nPrograma interrumpido por el usuario.")
