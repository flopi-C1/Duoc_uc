print ("Bienvenido a la calculadora")

num1=int (input("Ingrese el primer numero: "))
num2=int (input("Ingrese un segundo numero: "))

num3=int (input("Ingrese un tercer numero: "))

while True:
    print ("Menu de opciones")
    print ("1. Sumar")
    print ("2. Restar")
    print ("3. Dividir")
    print ("4.Multiplicar")
    opc = int (input("Ingrse una opción: "))
    if opc ==1:
        print("La suma es:", num1 + num2+num3)
        break
    elif opc ==2:
        print ("La resta es: ", num1-num2-num3)
        break
    elif opc ==3:
        print ("La resta es: ",num1 / num2/num3)
        break
    elif opc ==4:
        print ("La multiplicacion es: ", num1*num2*num3)
        break


