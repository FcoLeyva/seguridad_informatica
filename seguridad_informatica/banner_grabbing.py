
import requests
from urllib.parse import urlparse


def banner_grabbing(url):

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    print("\n======================================")
    print("          BANNER GRABBING")
    print("======================================")

    try:
        respuesta = requests.get(
            url,
            timeout=10,
            allow_redirects=True,
            headers={"User-Agent": "BannerGrabbing/1.0"}
        )

        dominio = urlparse(respuesta.url).hostname

        print(f"\n[+] Sitio web: {dominio}")
        print(f"[+] URL final: {respuesta.url}")
        print(f"[+] Código HTTP: {respuesta.status_code}")
        print(f"[+] Protocolo: {urlparse(respuesta.url).scheme}")

        print("\n========== INFORMACIÓN DEL SERVIDOR ==========")

        servidor = respuesta.headers.get("Server", "No disponible")
        tecnologia = respuesta.headers.get(
            "X-Powered-By", "No disponible"
        )

        print(f"[+] Servidor: {servidor}")
        print(f"[+] Tecnología: {tecnologia}")

        print("\n========== CABECERAS HTTP ==========")

        for nombre, valor in respuesta.headers.items():
            print(f"{nombre}: {valor}")

    except requests.exceptions.Timeout:
        print("[-] Tiempo de espera agotado.")

    except requests.exceptions.ConnectionError:
        print("[-] No se pudo establecer conexión.")

    except requests.exceptions.RequestException as error:
        print(f"[-] Error: {error}")


def main():

    while True:

        url = input("\nIntroduce el sitio web: ").strip()

        if url:
            banner_grabbing(url)
        else:
            print("[-] Debes introducir una dirección.")

        continuar = input(
            "\n¿Deseas analizar otro sitio? (s/n): "
        ).lower().strip()

        if continuar != "s":
            print("\nRegresando al menú principal...")
            break


if __name__ == "__main__":
    main()
