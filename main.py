import random

print("Bienvenido a Piedra, Papel oo Tijera")
print("Elige: Piedra, Papel o Tijera")

user_wins = 0
computer_wins = 0
rounds = 3

for round_num in range(1, rounds +1):
    print(f"\nRonda {round_num}")

    user_choice = input("Tu elección: ").lower()
    options = ["piedra", "papel", "tijera"]

    valid_choice = user_choice in options

    while not valid_choice:
        print("Entrada no valida, intente con piedra, papel o tijera.")
        user_choice = input("Tu elección: ").lower()
        valid_choice = user_choice in options

    if user_choice not in options:
        print("Entrada no valida, intente con piedra, papel o tijera.")

    else:

        computer_choice = random.choice(options)

        print(f"La computadora elige: {computer_choice}")

        beats = {
            "piedra": "tijera",
            "papel": "piedra",
            "tijera": "papel"
        }
        user_wins_round = beats[user_choice] == computer_choice

        if user_choice == computer_choice:
            print("Empate")
        elif user_wins_round:
            print("Ganaste")
            user_wins += 1
        else:
            print("Perdiste")
            computer_wins += 1
print (f"\nResultado final: {user_wins} vs {computer_wins}")

if user_wins > computer_wins:
    print(f"\n¡Felicidades! Has ganado el juego.")
else:
    print(f"\nLo siento, has perdido el juego.")

