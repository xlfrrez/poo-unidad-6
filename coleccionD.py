
import os
import pickle

ARCHIVO_TXT = "carros.txt"
ARCHIVO_BIN = "carros.bin"


def crear_archivo():
    if not os.path.exists(ARCHIVO_TXT):
        with open(ARCHIVO_TXT, "w", encoding="utf-8") as archivo:
            pass

    if not os.path.exists(ARCHIVO_BIN):
        with open(ARCHIVO_BIN, "wb") as archivo:
            pickle.dump([], archivo)


def agregar_carro():
    try:
        nombre = input("Nombre del automovil: ").strip()
        marca = input("Marca: ").strip()
        modelo = input("Modelo: ").strip()
        anio = int(input("Año: "))
        pais = input("Pais de origen: ").strip()

        if not nombre or not marca or not modelo or not pais:
            raise ValueError("No puedes dejar campos vacios.")

        if anio < 1886 or anio > 2026:
            raise ValueError("El año del automovil no es valido.")

        velocidad = float(input("Velocidad maxima (km/h): "))
        potencia = float(input("Caballos de fuerza (HP): "))

        if velocidad <= 0 or potencia <= 0:
            raise ValueError("Los valores deben ser mayores que cero.")

        carro = {
            "nombre": nombre,
            "marca": marca,
            "modelo": modelo,
            "anio": anio,
            "pais": pais
        }

        with open(ARCHIVO_TXT, "a", encoding="utf-8") as archivo:
            archivo.write(
                f"{nombre}|{marca}|{modelo}|{anio}|{pais}\n"
            )

        try:
            with open(ARCHIVO_BIN, "rb") as archivo:
                datos = pickle.load(archivo)
        except (FileNotFoundError, EOFError):
            datos = []

        datos.append({
            "nombre": nombre,
            "velocidad": velocidad,
            "potencia": potencia
        })

        with open(ARCHIVO_BIN, "wb") as archivo:
            pickle.dump(datos, archivo)

        print("\n¡Automovil agregado correctamente!")

    except ValueError as error:
        print("Error en los datos:", error)

    except OSError as error:
        print("Error al trabajar con archivos:", error)

    finally:
        print("Proceso de registro finalizado.\n")


# 3. Mostrar todos los automóviles
def mostrar_coleccion():
    try:
        with open(ARCHIVO_TXT, "r", encoding="utf-8") as archivo:
            carros = archivo.readlines()

        if not carros:
            print("La coleccion esta vacia.")
            return

        print("\n===== MI COLECCION DE CARROS =====")

        for carro in carros:
            datos = carro.strip().split("|")
            print("------------------------------")
            print("Nombre:", datos[0])
            print("Marca:", datos[1])
            print("Modelo:", datos[2])
            print("Año:", datos[3])
            print("Pais:", datos[4])

    except FileNotFoundError:
        print("El archivo de texto no existe.")

    except OSError as error:
        print("Error al leer el archivo:", error)


def buscar_carro():
    try:
        nombre = input("Escribe el nombre del automovil: ").strip()

        if not nombre:
            raise ValueError("El nombre no puede estar vacio.")

        encontrado = False

        with open(ARCHIVO_TXT, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")

                if datos[0].lower() == nombre.lower():
                    print("\nAutomovil encontrado:")
                    print("Nombre:", datos[0])
                    print("Marca:", datos[1])
                    print("Modelo:", datos[2])
                    print("Año:", datos[3])
                    print("Pais:", datos[4])
                    encontrado = True

        if not encontrado:
            print("No se encontro ese automovil.")

    except FileNotFoundError:
        print("No existe el archivo de coleccion.")

    except ValueError as error:
        print("Error:", error)

    except OSError as error:
        print("Error al abrir el archivo:", error)


def mostrar_datos_binarios():
    try:
        with open(ARCHIVO_BIN, "rb") as archivo:
            datos = pickle.load(archivo)

        if not datos:
            print("No hay estadisticas registradas.")
            return

        print("\n===== ESTADISTICAS DE LOS CARROS =====")

        for carro in datos:
            print("------------------------------")
            print("Automovil:", carro["nombre"])
            print("Velocidad maxima:", carro["velocidad"], "km/h")
            print("Potencia:", carro["potencia"], "HP")

    except FileNotFoundError:
        print("El archivo binario no existe.")

    except (pickle.UnpicklingError, EOFError) as error:
        print("Error al leer los datos binarios:", error)

    except OSError as error:
        print("Error al abrir el archivo:", error)


def menu():
    crear_archivo()

    while True:
        print("\n===== MI COLECCION DIGITAL DE CARROS =====")
        print("1. Agregar automovil")
        print("2. Mostrar coleccion completa")
        print("3. Buscar automovil por nombre")
        print("4. Mostrar datos binarios")
        print("5. Salir")

        try:
            opcion = int(input("Selecciona una opcion: "))

            if opcion == 1:
                agregar_carro()

            elif opcion == 2:
                mostrar_coleccion()

            elif opcion == 3:
                buscar_carro()

            elif opcion == 4:
                mostrar_datos_binarios()

            elif opcion == 5:
                print("¡Gracias por utilizar la coleccion!")
                break

            else:
                print("Opcion no valida.")

        except ValueError:
            print("Debes ingresar un numero válido.")
menu()