import random
while True:
    print("que quieres saber ahora?(1plantar)(2cuanto se tardara esto en desconponerse?)") 
    respuesta=input()
    respuestab=("se tardara entre:")
    if respuesta=="nada":
        print("chau")
        break
    elif respuesta =="1":
        print("¿Qué quieres plantar?")
        planta = input().lower()

        if planta == "tomate":
            print("Necesita sol y riego frecuente. Crece en 2 a 3 meses")
        elif planta == "lechuga":
            print("Crece rápido, en 1 a 2 meses. Necesita riego constante")
        elif planta == "zanahoria":
            print("Tarda entre 2 a 4 meses y necesita suelo profundo")
        else:
            print("No tengo información sobre esa planta")


    elif respuesta =="2":
        print("cual es el tipo de basura?")
        tipob=input().lower()
        if tipob == "organico":
            print(respuestab, "2 a 5 meses")
        elif tipob == "plastico":
            print(respuestab, "100 a 1000 años")
        elif tipob == "papel":
            print(respuestab, "2 a 5 meses")
        elif tipob == "electronico":
            print(respuestab, "muchos años, depende del material")
else:
    PRINT("OPCION NO VALIDA")