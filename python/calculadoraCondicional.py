print("=======================")   
print("MI CALCULADORA")
print("=======================")

while True:
    print("")
    print("¿Que operacion deseas realizar?")
    print("1.sumar")
    print("2.restar")
    print("3.multiplicar")
    print("4.division")
    print("5.pontencia")


    opcion = input("Elige una opcion")

    if opcion =="1":
        num1 = input("ingresa el primer numero:")
        mum1 = int(num1)     
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2) 
        print("El resultado de la suma es:",num1+num2)

    elif opcion =="2":
        num1 =input("ingresa el primer numero")
        num1 =int(num1) 
        num2 =input("ingresa el sugundo numero")
        num2 =int(num2)
        print("La resta es:",num1 - num2)

    elif opcion =="3":
        num1 = input("ingresa el primer numero")
        num1 = int(num1)
        num2 =input("ingresa el segundo numero")
        num2 =int(num2)
        print("La multiplicacion es:",num1*num2)
        