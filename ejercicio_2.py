import os
os.system("clear")

#Construya un programa en Python que permita gestionar un sistema simple de estaciones de trabajo para un centro de cómputo por medio de un menú de opciones.
#El programa debe comenzar con 25 estaciones disponibles previamente cargadas.

#Interfaz del Programa
#Bienvenida
#¡Bienvenido al sistema de gestión de estaciones del Centro de Cómputo!

#Menú Principal
#El programa debe mostrar el siguiente menú:

#=== MENÚ PRINCIPAL ===
#1.	Estaciones disponibles
#2.	Asignar estación
#3.	Liberar estación
#4.	Historial de uso
#5.	Salir

#Funcionalidades del Sistema
#1. Estaciones Disponibles
#	Mostrar la cantidad de estaciones disponibles en el centro.
#	Este valor debe actualizarse conforme se realicen asignaciones o liberaciones.

#2. Asignar Estación
#	Permite asignar estaciones a usuarios.
#	Se debe solicitar la cantidad de estaciones a asignar.
#	Este número debe cumplir las siguientes validaciones:
#o	No puede ser menor o igual a 0.
#o	No debe superar la cantidad de estaciones disponibles.

#3. Liberar Estación
#	Permite liberar estaciones de usuarios.
#	Se debe solicitar la cantidad de estaciones a liberar, validando que:
#	Sea mayor a 0.
#	No supere la capacidad máxima (25 estaciones).
#	Esta acción incrementará el número de estaciones disponibles.

#4. Historial de Uso
#	Mostrar la cantidad de asignaciones realizadas durante la sesión.
#	Las liberaciones disminuyen el historial.
#	 Las asignaciones aumentan el historial.

#5. Salir del Sistema
#	Al seleccionar esta opción, el programa debe finalizar su ejecución mostrando el mensaje:
#"Gracias por utilizar nuestro software, hasta la próxima."

#Si el usuario desea asignar estaciones, se debe validar que haya suficiente capacidad disponible. En caso de que no haya suficientes, debe informarse al usuario. La opción 4 debe mostrar el total de asignaciones realizadas durante la sesión (contador separado). El programa debe repetirse hasta que el usuario elija salir.

#lista
lista_menu = [1,2,3,4,5] #creo esta lista para despues no tener que poner un if menu >5 or menu <=0

#contadores
contador_estaciones = 25
contador_asignaciones = 0
contador_liberaciones = 0
contador_historial = 0
#flag lol
flag = True

print("¡Bienvenido al sistema de gestión de estaciones del Centro de Cómputo!")
try:
    #menu
    while flag: #flag para su bucle loco
        print("\n=== MENÚ PRINCIPAL ===\n")
        print("1.Estaciones disponibles")
        print("2.Asignar estación")
        print("3.Liberar estación")
        print("4.Historial de uso")
        print("5.Salir")
        menu = int(input("Escoja una opcion:\n"))
        #verificar que la opcion este dentro del menu usando la lista antes mencionada
        while menu not in lista_menu: 
            print("\nOpcion escogida no es valida.\n")
            print("\n=== MENÚ PRINCIPAL ===\n")
            print("1.Estaciones disponibles")
            print("2.Asignar estación")
            print("3.Liberar estación")
            print("4.Historial de uso")
            print("5.Salir")
            menu = int(input("Escoja una opcion:\n"))
        
        #opcion 1
        if menu == 1:
            print(f"\nLa cantidad de estaciones disponibles es: {contador_estaciones}")
        
        #opcion 2
        elif menu == 2:
            if contador_estaciones == 0:
                print("\nNo se pueden asignar más estaciones.")
            elif contador_estaciones > 0: #revisar que se tengan estacioens disponibles
                asignar = int(input("\nEscoga cuantas estaciones desea asignar:\n"))
                while asignar > contador_estaciones: #revisar que no se pueda asignar más estaciones de las disponibles
                    print("\nNo se puede asignar más estaciones de las que estan disponibles.")
                    asignar = int(input("\nEscoga cuantas estaciones desea asignar:\n"))
                contador_estaciones = contador_estaciones - asignar
                contador_asignaciones = contador_asignaciones + asignar #el contador mi loco
        
        #opcion 3
        elif menu == 3:
            if contador_estaciones == 25: #revisar si esta a capacidad maxima
                print("\nCapacidad de estaciones al maximo.")
            else:
                liberar = int(input("\nIngrese cuantas estaciones desea liberar:\n"))
                while liberar <= 0 or liberar > 25 or (liberar + contador_estaciones) > 25: #se revisa que no sea un valor negativo, no se liberen más de 25 estaciones y no se supere la capacidad maxima de 25 estaciones.
                    print("\nEl valor ingresado no puede ser menor que 0 o liberar más de la capacidad maxima (25 estaciones).")
                    liberar = int(input("\nIngrese cuantas estaciones desea liberar:\n"))
                contador_liberaciones = contador_liberaciones + liberar
                contador_estaciones = contador_estaciones + liberar #el otro contador loco

        #opcion 4
        elif menu == 4:
                contador_historial = contador_asignaciones - contador_liberaciones #te sere sincero baki, no me quedo tan claro lo que querian pero imagino que es esto
                print("\n----Historial----\n")
                print(f"Asignaciones realizadas: {contador_historial}")

        
        #opcion 5
        elif menu == 5:
            print("\nGracias por utilizar nuestro software, hasta la próxima.")
            flag = False #aqui matamos la cosa mis cabros


except:
    print("Valor ingresado no es valido")



    