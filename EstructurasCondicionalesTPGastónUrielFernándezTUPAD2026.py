edad=int(input("Coloque su edad por favor: "))
if edad >=18:
    print(f"Usted es mayor de edad.")

nota=float(input("Por favor ingrese su nota "))
if nota >= 6:
    print(f"Aprobado")
elif nota <= 6:
    print(f"Desaprobado")

numeropar=int(input("ingrese solo números pares por favor "))
if numeropar % 2 == 0:
    print(f"El número ingresado es par")
else:
    print(f"El número ingresado es impar.")

edad=int(input("Hola! ingresa tu edad por favor. "))
if edad < 12:
    print(f"Eres un niño/niña")
elif edad >= 12 and edad < 18:
    print(f"Eres un adolescente")
elif edad >= 18 and edad < 30:
    print(f"Eres un adulto/adulta joven")
elif edad > 30:
    print(f"Eres un adulto")

seña=input("Ingrese una contraseña de entre 8 y 14 caracteres por favor ")
longitudseña = len(seña)
if len(seña) < 8 or len(seña) > 14:
    print(f"Ingrese una contraseña correcta por favor. ")   
elif len(seña) > 8 or len(seña) < 14:
    print(f"Ha ingresado una contraseña correcta! ")

kWh=float(input("Ingrese el consumo mensual de energía eléctrica en (kwh) porfavor "))
if kWh < 150:
    print(f"Consumo bajo.")
elif kWh > 150 and kWh <= 300:
    print(f"Consumo medio.")
elif kWh > 300 and kWh <= 500:
    print(f"Consumo alto.")
elif kWh > 500:
    print("Considere medidas de ahorro energético por favor.")

frase = input("ingrese una frase o palabra por favor ")
vocales = "aeiouAEIOU"
ultima_letra= frase[-1]
if ultima_letra in vocales:
    print(f"{frase}{"!"}")
else: print(f"{frase}")

nombre=input("Ingrese su nombre por favor. ")
nombre2=input("ingrese un numero dependiendo la opción que usted desee: Opción 1 si quiere su nombre en mayúsculas, opción 2 si desea su nombre en minúsculas u opción 3 si desea solo la primer letra de su nombre en mayúscula.")
if nombre2 == '1':
    print(nombre.upper())
elif nombre2 == '2':
    print(nombre.lower())
elif nombre2 == '3':
    print(nombre.title())

magnitud=float(input("Por favor ingrese la magnitud de un terremoto. "))

if magnitud < 3:
    print("Muy leve (Imperceptible).")
elif magnitud >= 3 and magnitud < 4:
    print("Leve (Ligeramente imperceptible).")
elif magnitud >= 4 and magnitud < 5:
    print("Moderado (Sentido por personas, pero generalmente no causa daños).")
elif magnitud >= 5 and magnitud < 6:
    print("Fuerte (Puede causar daños en estructuras débiles).")
elif magnitud >= 6 and magnitud < 7:
    print("Muy fuerte, (Puede causar daños significativos).")
elif magnitud >= 7:
    print("Extremo (Pede causar graves daños a gran escala).")

hemisferio=input("Ingrese en cual emisferio se encuentra por favor N/S. ")
mes=int(input("Que mes del año es (Elegir del 1 al 12)?. "))
dia=int(input("Que día es hoy (Número)?. "))

mes = max(1, min(12, mes)) 
dia = max(1, min(31, dia))


if hemisferio.upper() == 'N': 
    if (mes == 12 and dia >= 21) or (1 <= mes <= 2) or (mes == 3 and dia < 21):
        print("invierno")
    elif (mes == 3 and dia >= 21) or (4 <= mes <= 5) or (mes == 6 and dia < 21):
        print("primavera")
    elif (mes == 6 and dia >= 21) or (7 <= mes <= 8) or (mes == 9 and dia < 21): 
        print("verano")
    else: 
        print("otoño")
elif hemisferio.upper() == 'S':
    if (mes == 6 and dia >= 21) or (7 <= mes <= 8) or (mes == 9 and dia < 21):
        print("invierno")
    elif (mes == 9 and dia >= 21) or (10 <= mes <= 11) or (mes == 12 and dia < 21):
        print("primavera")
    elif (mes == 12 and dia >= 21) or (1 <= mes <= 2) or (mes == 3 and dia < 21):
        print("verano")
    else: 
        print("otoño")








