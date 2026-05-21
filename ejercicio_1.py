import os
os.system("clear")

#Desarrolla un programa en Python que administre los registros de proyectos recién asignados a la Empresa de Consultoría Estratégica. El programa debe validar correctamente todos los datos ingresados. Por ejemplo, si se solicita el presupuesto asignado o la duración del proyecto, el usuario solo debe poder ingresar números enteros positivos.

#Requisitos del Sistema

#1. Clasificación y Funcionalidades Principales
#El sistema deberá:
#	Clasificar a los proyectos según su presupuesto asignado.
#	Contabilizar cuántos son Estratégicos y cuántos Tácticos.
#	Mostrar un resumen de registro al finalizar.

#2. Cantidad de Proyectos
#El programa debe pedir al usuario cuántos proyectos desea registrar.
#	Este valor debe ser un número entero positivo.
#	Si el usuario ingresa un valor inválido, se debe mostrar el siguiente mensaje hasta recibir una entrada correcta:
#"¡Cantidad inválida! Ingresa un entero positivo para continuar."

#3. Registro por Proyecto
#Código Proyecto
#	Debe tener al menos 6 caracteres.
#	No debe incluir espacios.
#	Ejemplos válidos: PROJ001EX, TASKMAX9, WORKGOLD4.

#Presupuesto Asignado
#	El usuario debe ingresar el presupuesto del proyecto (entero positivo).
#	Si se ingresa un valor incorrecto, se mostrará el mensaje:
#"¡Error presupuestario! Ingresa un número entero positivo para el presupuesto."

#4. Clasificación del Proyecto
#Dependiendo del presupuesto ingresado:
#	Si el presupuesto es mayor a 80000, el proyecto será Estratégico.
#	Si el presupuesto es menor o igual a 80000, el proyecto será Táctico.

#5. Contadores Automáticos
#El programa debe llevar un conteo durante el registro:
#	Número total de Proyectos Estratégicos.
#	Número total de Proyectos Tácticos.

#6. Salida Final
#Al finalizar el registro, el programa mostrará un resumen con el total de proyectos registrados.
#Por ejemplo:

#"¡La empresa cuenta con 4 Proyectos Estratégicos y 5 Proyectos Tácticos! ¡Ejecución autorizada!"


#contadores
contador_estrategico = 0
contador_tactico = 0

#inputs

try:
    print("Bienvenido a nuestro programa de administracion de proyectos.\n")
    #ingreso cantidad proyectos
    cantidad_proyectos = int(input("Ingrese cantidad de proyectos:\n"))
    while cantidad_proyectos <= 0: #validar que el numero no sea menor o igual a 0
        print("El valor ingresado no es valido, no puede ser menor o igual a 0.")
        cantidad_proyectos = int(input("Ingrese cantidad de proyectos:\n"))
        
    #ejecutar codigo la cantidad de proyectos que haya
    for x in range (1,cantidad_proyectos+1): 
        nombre = input(f"Ingrese nombre proyecto {x}:\n")
        while len(nombre) < 6 or " " in nombre : #verificar que el nombre sea de al menos 6 caracteres y que no tenga espacio
            print("El nombre del proyecto debe tener al menos 6 caracteres y no tener espacio.")
            nombre = input(f"Ingrese nombre proyecto {x}:\n")
        presupuesto = int(input("Ingrese presupuesto proyecto:\n")) #verificar que el presupuesto sea positivo
        while presupuesto <= 0:
            print("¡Error presupuestario! Ingresa un número entero positivo para el presupuesto.")
            presupuesto = int(input("Ingrese presupuesto proyecto:\n"))
        #contador presupuesto estrategico
        if presupuesto > 80000: 
            contador_estrategico = contador_estrategico + 1
        #contador presupuesto tactico
        elif presupuesto <= 80000: 
            contador_tactico = contador_tactico + 1
    
    #prints
    print("\n----Resumen----\n")
    print(f"¡La empresa cuenta con {contador_estrategico} proyectos Estratégicos y {contador_tactico} proyectos Tácticos! ¡Ejecución autorizada!")
except:
    print("Un valor ingresado no es valido")

