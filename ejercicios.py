## EJERCICIOS NIVEL 1 
## pide tu nombre y apellido por separado y muéstralos juntos con + (concatenación simple).
nombre = input("Cual es tu nombre ? ")
apellido = input("cual es tu apellido ?")
print(nombre + " " + apellido)

## Pide tu edad y muéstrala dentro de una frase usando f-strings.
edad = input("Dime tu edad")
print(f"tu edad es {edad}")

# Pide un número decimal, conviértelo a entero con int() y muéstralo.
numero = (float(input("Pon cualquier numero que sea decimal no entero:")))
numero_entero = int(numero)
print(numero_entero)

## Pide un número entero al usuario y conviértelo a int. Luego súmale 10 y muéstralo.
usuario_numero = int(input("Dame un numero el que sea:"))
numero_sumado = usuario_numero + 10
print(numero_sumado)

## Pide un número decimal y conviértelo a float. Luego divídelo entre 2 y muéstralo.
usuario_numero1 = float(input("Dame un numero decimal para dividirlo en 2:"))
conversion = usuario_numero1 / 2
print(conversion)

## Pide un número decimal, conviértelo a float y luego a int para quitarle los decimales. Muéstralo.
numero_decimal = float(input("Dame un numero decimal: "))
numero_decimal = int(numero_decimal)
print(numero_decimal)

## Pide dos números decimales en inputs separados, conviértelos a float y muéstralos sumados.
numero_decimal1 = float(input("Dame un numero decimal"))
numero_decimal2 = float(input("Dame un numero decimal"))
print(numero_decimal1 + numero_decimal2)

## Pide la edad actual (entero) y cuántos años quieres sumar (entero). Convierte ambos y muestra la edad resultante.

edad_actual = int(input("Dime tu edad actual:"))
suma_edad = int(input("Cuantos años le  quieres sumar a tu edad:"))
total = edad_actual + suma_edad
print(f"tu edad con la suma es de {total}")



## ##  EJERCICIOS NIVEL 2
## Pide dos números enteros y muestra: Suma, resta, multiplicación, división normal, división al piso, módulo y potencia.

numero_entero_1 = int(input("Pon cualquier numero entero:"))
numero_entero_2 = int(input("Pon otro cualquier numero entero:"))
suma = numero_entero_1 + numero_entero_2;
resta = numero_entero_2 - numero_entero_1;
multiplicacion = numero_entero_2 * numero_entero_1;
division = numero_entero_2 / numero_entero_1;
division_piso = numero_entero_1 // numero_entero_2;
modulo = numero_entero_1 % numero_entero_2;
potencia = numero_entero_1 ** numero_entero_2;

print(f"La suma de tus numeros es de {suma}, la resta es de {resta} la multiplicacion es de {multiplicacion}, la division es de {division} la division al piso es de {division_piso} tu modulo es de {modulo} y por ultimo tu potencia es de {potencia}")


## Pide una frase, muéstrala: En mayúsculas con .upper(), En minúsculas con .lower(),Separada por espacios usando .split() 

frase = input("Por favor proporciona una frase o un texto que desees en mayusculas o minusculas:")
mayus = frase.upper()
minus = frase.lower()
separadas = frase.split()
print(f"Este es tu texto en mayusculas: {mayus}, este es tu texto en minusculas:{minus} y este es tu texto con espacios: {separadas} ")

## Pide una frase y una letra, y muestra: En qué índice aparece esa letra por primera vez (.index() o .find()).Si no aparece, muestra "No encontrada".

frase_1 = input("Pon cualquier frase:")
letra = input("pon cualquier letra:")
frase_1 = frase_1.find(letra)
print(frase_1)

## EJERCICIOS NIVEL 3 
## Pide 3 comidas favoritas y guárdalas en una lista. Luego agrega una cuarta con .append(), Elimina la primera con.pop() Muestra la lista final.

comida_uno = input("Dime tu primera comida favorita:")
comida_dos = input("Dime tu segunda comida favorita: ")
comida_tres = input("Dime tu tercera comida favorita:")
comidas = comida_uno,comida_dos,comida_tres
lista = [comidas]
lista.append("Menudo")
print(lista)

## Pide dos listas de 3 números cada una y: Únelas en una sola lista, Ordena la lista resultante con .sort(), Invierte el orden con .reverse().

numero_uno = int(input("Proporcioname cualquier numero entero:"))
numero_dos = int(input("Proporcioname un segundo numero entero:"))
numero_tres = int(input("Proporcioname un tercer numero entero:"))
lista_numeros= [numero_uno,numero_dos,numero_tres]

numero_uno_entero = int(input(" otra vez Proporcioname cualquier numero entero:"))
numero_dos_entero = int(input("otra vez Proporcioname un segundo numero entero:"))
numero_tres_entero = int(input(" otra vez Proporcioname un tercer numero entero:"))
segunda_lista = [numero_uno_entero,numero_dos_entero,numero_tres_entero]

listas_juntas = lista_numeros + segunda_lista
menor_mayor = listas_juntas
menor_mayor.sort()

print(f"Tu lista de menor a mayor es: {menor_mayor}")

mayor_menor = menor_mayor
mayor_menor.reverse()

print(f"Tu lista de mayor a menor es: {mayor_menor}")

## EJERCICIOS NIVEL 4 
## Crea un diccionario que guarde: Nombre, apellido, edad y ciudad (todos por input)Muestra solo la ciudad y la edad.

nombre = input("Dime tu nombre:")
apellido = input("Dime tu apellido:")
edad = input("Dime tu edad:")
ciudad = input("Dime tu ciudad:")

diccionario = {"nombre":nombre,"apellido":apellido,"edad":edad,"ciudad":ciudad}
print(diccionario["ciudad"])
print(diccionario["edad"])

## Crea un diccionario con dos claves: "colores" con una lista de 3 colores, "numeros" con un diccionario que tenga "pares" y "impares" como claves.
## Muestra el segundo color y todos los impares.

datos = {"colores":["azul","rojo","verde"],"numeros":{"pares":[2,4,6],"impares":[3,6,9]}}

print(datos["colores"][1])
print(datos["numeros"]["impares"])

### EJERCICIOS NIVEL 5
## Crea una tupla (x, y) con dos números ingresados por el usuario y muéstralos por separado usando desempaquetado.

x = int(input("Ingresa el primer numero:"))
y = int(input("Ingresa el segundo numero:"))
tupla = (x,y)
a,b = tupla
print(type(a))
print(type(b))
print(a,b)

""" tupla es del tipo tuple → (5, 7)

Cuando haces a, b = tupla, Python saca los elementos de la tupla y los guarda en variables individuales.

a será un int (el primer número).

b será un int (el segundo número).

Por eso cuando imprimes type(a) y type(b) te da <class 'int'>."""

## desempaquetado en tuples: Tienes que pedirle al usuario tres colores favoritos, guardarlos en una tupla, y luego hacer desempaquetado en tres variables diferentes (c1, c2, c3).

color_uno = input("Dime tu primer color favorito:")
color_dos = input("Dime tu segundo color favorito:")
color_tres = input("Dime tu tercer color favorito:")

tupla = (color_uno,color_dos,color_tres) ## guardamos en un tuple
c1,c2,c3 = tupla ## desempaquetado

print(f"Tu primer color favorito es: {c1}")
print(f"Tu segundo color favorito es: {c2}")
print(f"Tu tercer color favorito es: {c3}")


## Desempaquetando con *resto:

""" 1.Crea una tupla con 5 números enteros que tú elijas.
2.Desempaqueta el primer número en una variable llamada primero, el último número en una variable llamada ultimo y todos los del medio en una variable llamada resto.
3.Imprime primero, resto y ultimo por separado para ver qué contiene cada uno."""

numeros = (10,30,45,1,0)
primero, *resto ,ultimo = numeros
print(primero) ## se desempaqueto el primer valor 
print(*resto) ## se desempaquetaron los de en medio. forzoso debes de ocupar el : * en la variable y en el print  
print(ultimo) ## se desempaqueto el segundo valor 


## Crea un set con 3 nombres, agrega uno más, elimina otro y muestra el set final.
## todo: forma mal hecha de hacerlo
"""nombres = {"samuel","pablo","negrete"}
nuevo_nombre = nombres
nuevo_nombre.add("ricardo")
print(f"El nombre agregado es {nuevo_nombre}")
nombre_eliminado = nuevo_nombre 
nombre_eliminado.pop()
print(f"El nombre eliminado es {nombre_eliminado}")
"""
nombres = {"samuel","pablo","negrete"}
nombres.add("ricardo")

print(f"El nombre agregado es {nombres}")

nombre_eliminado = nombres 
nombre_eliminado.remove("pablo")

print(f"El nombre eliminado es {nombre_eliminado}")

## NIVEL 6 -- EJERCICIOS INTEGRADORES

##Calculadora de comisiones : Pide: nombre, matrícula y ventas del mes (float), Calcula la comisión del 13% redondeada a 2 decimales, Muestra el resultado con un mensaje usando f-string.

nombre_uno = input("Hola Muy Buenas tardes, ¿como te llamas ?")
matricula = input("Me puedes proporcionar tu matricula:")
venta = input("Cuanto has vendido en este mes ? ")
venta = float(venta)
ingreso = round(venta * 13 / 100,2)

print(f"Hola {nombre_uno} con matricula {matricula} tu comision por tus ventas de este mes son de {ingreso}, Hasta luego!!")

## Analizador de texto: Pide un texto largo, Muestra cuántos caracteres tiene (len), Muestra si la palabra "python" está en el texto, Reemplaza una palabra del texto con .replace() y muéstralo.

introduccion = input("¡Hola!, Este es un analizador de texto, presiona enter para iniciar")
texto = input("ingresa cualquier texto: ").lower()

letra_uno = input("Ahora vas a ingresar 3 letras de tu eleccion, primero pon una primera letra:").lower()
letra_dos = input("Ingresa la segunda letra:").lower()
letra_tres = input("Ingresa la tercera letra:").lower()

letra_uno_unida = str(letra_uno)
letra_dos_unida = str(letra_dos)
letra_tres_unida = str(letra_tres)

print(f"Tu primera letra se repite {texto.count(letra_uno_unida)} veces en tu texto, tu segunda letra se repite "
      f"{texto.count(letra_dos_unida)} veces, tu tercera letra se repite {texto.count(letra_tres_unida)} veces.")

## Aqui esta la logica si se podria de decir asi, es la lagica para sacar el total de palabras en el texto proporcionado
longitud_de_texto = texto.split()
largo = longitud_de_texto
largo = len(largo)
print(f"Tu texto tiene un total de: {largo} palabras")


## logica para poder sacar la primera letra y la ultima letra del texto
primera_letra = texto[0]
segunds_letra = texto[-1]
print(f"La primera letra de tu texto es: {primera_letra}, y la ultima letra de tu texto es: {segunds_letra}")

## logica para poner el texto al reves
texto_al_reves = longitud_de_texto
texto_al_reves.reverse()

## logica para poner el texto al reves con espacios sin que se vea como una lista
texto_al_reves = " ".join(texto_al_reves)
print(f"Tu texto al reves se ve asi: {texto_al_reves}")

## logica para verificar si python esta en el texto
condicion = texto
verificacion = "python" in condicion

dic = {"la palabra Python aparece en tu texto?": verificacion}
print(dic)

## NIVEL 8 , (que en realidad es parte del 7 pero asi se ve mejor)

## Sistema de registro: Pide nombre, apellido, edad y ciudad, Guarda todo en un diccionario, Guarda el diccionario dentro de una lista de usuarios, Pide otro usuario y guárdalo igual, Muestra la lista final de usuarios.

name = input("Dime tu nombre:").lower()
last_name = input("Dime tu apellido:").lower()
town = input("Dime tu ciudad:").lower()

dic = {"name":name,"lastName":last_name,"town":town}

name_second = input("Dime tu nombre:").lower()
last_name_second = input("Dime tu apellido:").lower()
second_twon = input("Dime tu ciudad:").lower()

dic_two = {"name":name_second,"lastName":last_name_second,"town":second_twon}

user_list = [dic,dic_two]

print(user_list)


