 #=======================
 #PROYECTO: IMPACTO FOTOGRÁFICO
 #SISTEMA DE GESTIÓN FOTOGRAFICA 
 #=======================

print("=======================")
print("IMPACTO FOTOGRÁFICO")
print("SISTEMA DE GESTIÓN FOTOGRAFICA ")
print("=======================")

print("BIENVENIDO AL SISTEMA DE GESTIÓN FOTOGRAFICA")
print("REGISTRO DE CLIENTES")

clientes = []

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
 
print("\nLISTA DE CLIENTES REGISTRADOS") 

for cliente in clientes:
    print("========================")
    print("Nombre:", cliente["Nombre"])
    print("Teléfono: ", cliente["Telefono"])
    print("========================")