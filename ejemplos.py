numero_uno = int(input("Numero:"))
numero_dos = int(input("Numero:"))
lista = [numero_uno,numero_dos] 

numero_tres = int(input("Numero:"))
numero_cuatro = int(input("Numero:"))
lista_dos = [numero_tres,numero_cuatro]

lista_unida = lista + lista_dos
lista_con_sourt = lista_unida
menor_mayor = lista_con_sourt
menor_mayor.sort()

print(menor_mayor)

mayor_menor = menor_mayor
mayor_menor.reverse()

print(mayor_menor)


