import random

from clases.enemigo import Enemigo
from clases.jugador import Jugador


def main():
    nombre_jugador = input("Bienvenidos a la Aventura! Ingresa tu nombre: ")
    jugador = Jugador(nombre_jugador)


    enemigos = [Enemigo("Alien", 50, 10), Enemigo("Blade", 20, 5), Enemigo("Frank", 70, 15)]

    print("Comienza la Aventura paaaaaa!")

    while True:
        enemigo_actual = random.choice(enemigos)
        print(f"Te encuentras con un {enemigo_actual.nombre} en tu camino")

        while enemigo_actual.salud > 0:
            accion = input("qué deseas hacer? (atacar/hui): ").lower()

            if accion == "atacar":
                dano_jugador = jugador.atacar()
                print(f"Has atacado al {enemigo_actual.nombre} y le has causado {dano_jugador} de dano")
                enemigo_actual.recibir_dano(dano_jugador)

                if enemigo_actual.salud > 0:
                    dano_enemigo = enemigo_actual.atacar() 
                    print(f"El {enemigo_actual.nombre} te atacó y te causó {dano_enemigo} de daño")
                    jugador.recibir_dano(dano_enemigo)
            
            elif accion == "huir":
                print("Has decidido huir del combate. Pichi!")
                break
        
        if jugador.salud <= 0:
            print("Pucha! Perdiste la partida")
            break

        jugador.ganar_experiencia(20)

        continuar = input("Quieres seguir explorando (s/n): ").lower()

        if continuar != "s":
            print("Gracias por participar del juego")
            break


if __name__ == "__main__":
    main()