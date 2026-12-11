 #=======================
 #PROYECTO: IMPACTO FOTOGRÁFICO
 #SISTEMA DE GESTIÓN FOTOGRAFICA 
 #=======================



import pandas as pd
import matplotlib.pyplot as plt
import requests 


print("=======================")
print("IMPACTO FOTOGRÁFICO")
print("SISTEMA DE GESTIÓN FOTOGRAFICA ")
print("=======================")

print("BIENVENIDO AL SISTEMA DE GESTIÓN FOTOGRAFICA")
print("REGISTRO DE CLIENTES")


clientes = []

def registrar_cliente():

    continuar = "si"

    while continuar == "si":


     print("\nREGISTRO DE CLIENTES")

     cliente = input("Nombre del Cliente: ")
     telefono = input("Teléfono del Cliente: ")

     nuevo_cliente = {
        "Nombre": cliente,
        "Telefono" : telefono
     }

     clientes.append(nuevo_cliente)
     with open("clientes.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"Nombre: {cliente}\n")
        archivo.write(f"Teléfono: {telefono}\n")    
        archivo.write("========================\n")
        
     print("\nCLIENTE REGISTRADO" ) 
     continuar = input("¿ desea registrar otro cliente? (si/no): ")


def consultar_clientes(): 
    print("\nLISTA DE CLIENTES REGISTRADOS") 

    try:         
        with open("clientes.txt", "r", encoding="utf-8") as archivo:
             contenido=archivo.read()

        
        if contenido:
            print(contenido)
        else:
            print("No hay clientes registrados.")


    except FileNotFoundError:
         print("Todavía no existe un archivo de clientes.")


def menu_principal():
   while True:
      print("\n====IMPACTO FOTOGRÁFICO====")
      print("1. registrar cliente")
      print("2. consultar clientes")
      print("3. salir")

      opción = input("seleccione una opción: ")
      if opción=="1":
         registrar_cliente()
      elif opción=="2":
         consultar_clientes()
      elif opción=="3":
         print("Saliendo del sistema...")
         break
      else:
         print("Opción no válida. Por favor, seleccione una opción válida.")
menu_principal()