nombre1 = input ("¿Como se llamará el jugador 1?: ")
nombre2 = input ("¿Como se llamará el jugador 2?: ")

jugador1= input ("¡Hoja jugador1!¿Que eliges? ¿Piedra, papel o tijeras? ")
jugador2= input ("¡Hoja jugador2!¿Que eliges? ¿Piedra, papel o tijeras? ")

condicion1 = jugador1 == "tijera" and jugador2 == "piedra"
condicion2 = jugador1 == "papel" and jugador2 == "piedra"
condicion3 = jugador1 == "tijeras" and jugador2 == "papel"
condicion4 = jugador1 == "piedra" and jugador2 == "tijera"

if jugador1 == jugador2: 
    print("¡Ha sido un empate!")
elif condicion1 or condicion2 or condicion3 or condicion4:
    print ("Ha ganado", nombre1)
else :
    print ("Ha ganado", nombre2)