def main():
    print("¡Bienvenido al programa de menús!")
    print("\nSeleccione un menú:")
    print("1. Menú de papas")
    print("2. Menú de limones ")
    print("3. Menú de uvas")
    print("4. Menú de frutaX")
    print("5. Salir")

def menu_secundario():
  print("\n..........MENU..........")
  print("1. Entrenar")
  print("2. Clasificar")
  print("3. Salir")

while True:
    main()
    opcion = input("Elija una opción: ")
    if opcion == "1":
     while True:
        menu_secundario()
        opcion2 = int(input("Que desea hacer: "))

        if opcion2 == 1:
         from papas import entrenar_perceptronpapa, papas
         papas = []
         entrenar_perceptronpapa()
        elif opcion2 == 2:
         from papas import clasificar_papa, datos_papas
         datos_papas = []
         clasificar_papa()
        elif opcion2 == 3:
          print("Saliendo...")
          break
        else:
          print("Opcion incorrecta.")

    elif opcion == "2":
     while True:
        menu_secundario()
        opcion2 = int(input("Que desea hacer: "))

        if opcion2 == 1:
         from limones import entrenar_perceptron, limones
         limones = []
         entrenar_perceptron()
        elif opcion2 == 2:
         from limones import clasificar_fruta, datos_limones
         datos_limones = []
         clasificar_fruta()
        elif opcion2 == 3:
          print("Saliendo...")
          break
        else:
          print("Opcion incorrecta.")
    elif opcion == "3":
     while True:
        menu_secundario()
        opcion2 = int(input("Que desea hacer: "))

        if opcion2 == 1:
         from uvas import entrenar_perceptronuva, uvas
         uvas = []
         entrenar_perceptronuva()
        elif opcion2 == 2:
         from uvas import clasificar_uva, datos_uvas
         datos_uvas = []
         clasificar_uva()
        elif opcion2 == 3:
          print("Saliendo...")
          break
        else:
          print("Opcion incorrecta.")
     
    elif opcion == "4":
     while True:
        menu_secundario()
        opcion2 = int(input("Que desea hacer: "))

        if opcion2 == 1:
         from fruta import entrenar_perceptronfrutax, frutax
         frutax = []
         entrenar_perceptronfrutax()
        elif opcion2 == 2:
         from fruta import clasificar_frutax, datos_frutax
         datos_frutax = []
         clasificar_frutax()
        elif opcion2 == 3:
          print("Saliendo...")
          break
        else:
          print("Opcion incorrecta.")
    elif opcion == "5":
     print("Saliendo del programa.")
     break
    else:
     print("Opción no válida. Intente de nuevo.")
