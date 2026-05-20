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
#	Si el presupuesto es menor o igual a 80, el proyecto será Táctico.

#5. Contadores Automáticos
#El programa debe llevar un conteo durante el registro:
#	Número total de Proyectos Estratégicos.
#	Número total de Proyectos Tácticos.

#6. Salida Final
#Al finalizar el registro, el programa mostrará un resumen con el total de proyectos registrados.
#Por ejemplo:

#"¡La empresa cuenta con 4 Proyectos Estratégicos y 5 Proyectos Tácticos! ¡Ejecución autorizada!"



