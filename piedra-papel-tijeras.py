
nombre1 = input("¿como se llama el jugador 1?: ")
nombre2 = input("¿como se llama el jugador 2?: ")

turno = 1
while turno <= 3:
    print(f"Turno {turno}")
    jugador1 = input(f"Hola {nombre1}, que eliges? ¿Piedra, papel o tijeras?").lower()
    jugador2 = input(f"Hola {nombre2}, que eliges? ¿Piedra, papel o tijeras?").lower()

    condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

    if jugador1 == jugador2:
        print("Han empatado")
    elif condicion1 or condicion2 or condicion3:
        print("ha ganado ", nombre1)
    else: 
        print("ha ganado ", nombre2)

    turno += 1
    



