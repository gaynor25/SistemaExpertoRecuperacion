from logic import crear_hechos
from logic import obtener_reglas
from logic import MotorInferencia

def menu_distancia():
    print("\nDistancia del recorrido:")
    print("1. Corta")
    print("2. Media")
    print("3. Larga")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        return "corta"
    elif opcion == "2":
        return "media"
    elif opcion == "3":
        return "larga"
    else:
        print("Opción inválida")
        return menu_distancia()


def menu_clima():
    print("\nEstado del clima:")
    print("1. Bueno")
    print("2. Malo")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        return "bueno"
    elif opcion == "2":
        return "malo"
    else:
        print("Opción inválida")
        return menu_clima()


def menu_transporte_publico():
    print("\n¿Hay transporte público disponible?")
    print("1. Sí")
    print("2. No")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        return True
    elif opcion == "2":
        return False
    else:
        print("Opción inválida")
        return menu_transporte_publico()
    


def main():
    reglas = obtener_reglas()
    motor = MotorInferencia(reglas)

    print(" SISTEMA EXPERTO DE TRANSPORTE ")
    while True:
        distancia = menu_distancia()
        clima = menu_clima()
        transporte_publico = menu_transporte_publico()

        hechos = crear_hechos(distancia, clima, transporte_publico)
        regla, resultado = motor.inferir(hechos)

        print("\n--- RESULTADO ---")
        print("Hechos:", hechos)
        print("Regla aplicada:", regla)
        print("Recomendación:", resultado)

        print("\n¿Deseas evaluar otro caso?")
        print("1. Sí")
        print("2. No")
        salir = input("Selecciona una opción: ")

        if salir == "2":
            print("\nGracias por usar el sistema experto")
            break


if __name__ == "__main__":
    main()