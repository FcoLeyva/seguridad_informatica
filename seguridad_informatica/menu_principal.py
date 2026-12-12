
import dns
import ip_url
import subdominios
import banner_grabbing

opc = ""

while opc != "6":

    print("\n==============================================")
    print("Sistema para prueba de seguridad e informatica")
    print("Desarrollado por Francisco")
    print("==============================================")

    print("1. Obtener la IP de una URL")
    print("2. Buscar subdominios")
    print("3. DNS")
    print("4. Banner Grabbing")
    print("5. Opcion")
    print("6. Salir")

    opc = input("\nSeleccione una opcion: ")

    if opc == "1":
        ip_url.main()

    elif opc == "2":
        subdominios.main()

    elif opc == "3":
        dns.main()

    elif opc == "4":
        banner_grabbing.main()

    elif opc == "5":
        print("Opcion 5")

    elif opc == "6":
        print("Saliendo del sistema")

    else:
        print("Opcion no valida")

print("\nGracias por usar el sistema")
