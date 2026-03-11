
print("=== CALCULADORA DE PROPINAS ===\n")

divi = ("----------------------------------")
print(divi)
print("Buenas noches les entrego la cuenta")

try: 
    print(divi)
#Pidiendo el total de la cuenta
    total = float(input("Cuanto fue el total de la cuenta? $"))
    if total <= 0:
        print("La cuenta debe ser mayor que $0")
        exit()
        
    print(divi)
#Porcentaje brindado
    porcentaje = float(input("Que porcentaje de propina le gustaria brindar? %"))
    
    print(divi)
    if porcentaje < 0:
        print("El porcentaje no puede ser menor a 0")
        exit()
#Personas en la mesa
    personas = int(input ("Cuantas personas son? "))
    if personas <= 0:
        print("El numero de personas debe ser mayor a 0")
        exit()
    print(divi)
    
    #calculo de valor total
    valor_total = total * (100 + porcentaje)
    
    print(f"Valor Propina: ${(total * porcentaje / 100):.2f}")     
    print(divi)
    print(f"Valor Total: ${(valor_total / 100):.2f}")
    print(divi) 
    print(f"Valor por Persona: $ {(valor_total / 100 / personas):.2f}")
    print(divi)
    
except ValueError:
    print("Ups!, ese no es un numero valido")
except KeyboardInterrupt:
    print("Se ha interrumpido el programa, hasta luego")