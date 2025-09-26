from player import Player
from game import Game
from status import ShipOwner, ShipOrientation, ShipStatus

class Main:
    """
    Clase principal para ejecutar el juego Batalla Naval en terminal.
    Gestiona la interacción con el usuario y utiliza la clase Game para la lógica.
    """

    def __init__(self):
        print("¡Bienvenido a Batalla Naval!\n")
        self.player1 = Player(input("Nombre del Jugador 1: "), ShipOwner.PLAYER1)
        self.player2 = Player(input("Nombre del Jugador 2: "), ShipOwner.PLAYER2)
        self.game = Game(self.player1, self.player2)

    def ask_coordinates(self):
        """Solicita al usuario las coordenadas y las valida."""
        while True:
            try:
                entrada_x = input("Ingrese la coordenada X (0-9): ")
                entrada_y = input("Ingrese la coordenada Y (0-9): ")
                if not entrada_x.isdigit() or not entrada_y.isdigit():
                    print("Debe ingresar números enteros. Intente de nuevo.")
                    continue
                x = int(entrada_x)
                y = int(entrada_y)
                if 0 <= x < 10 and 0 <= y < 10:
                    return x, y
                else:
                    print("Coordenadas fuera de rango. Intente de nuevo.")
            except Exception as e:
                print(f"Error inesperado: {e}. Intente de nuevo.")

    def ask_orientation(self):
        """Solicita al usuario la orientación del barco y la valida."""
        while True:
            orient = input("Orientación (HORIZONTAL/VERTICAL) o (H/V): ").strip().upper()
            if orient == "H":
                orient = "HORIZONTAL"
            elif orient == "V":
                orient = "VERTICAL"
            if orient in ["HORIZONTAL", "VERTICAL"]:
                return ShipOrientation[orient]
            else:
                print("Orientación inválida. Debe ser HORIZONTAL, VERTICAL, H o V. Intente de nuevo.")

    def show_board(self, player):
        """Muestra el tablero del jugador en la terminal."""
        print(f"\nTablero de {player.name}:")
        player.board.display()

    def show_message(self, message):
        """Muestra un mensaje en la terminal."""
        print(message)

    def place_ships(self, player:Player):
        """Permite al jugador colocar todos sus barcos en el tablero."""
        self.show_message(f"\nColocación de barcos para {player.name}:")
        for ship in player.ship_list:
            placed = False
            while not placed:
                self.show_message(f"\nColocando {ship.ship_type.name} (tamaño {ship.ship_type.value})")
                self.show_board(player)
                x, y = self.ask_coordinates()
                orient = self.ask_orientation()
                if player.place_ship(ship.ship_type, x, y, orient):
                    self.show_message("Barco colocado correctamente.")
                    placed = True
                else:
                    self.show_message("No se pudo colocar el barco. Intente otra posición u orientación.!!!")

    def play(self):
        """Bucle principal del juego."""
        try:
            self.place_ships(self.player1)
            self.place_ships(self.player2)

            while not self.game.is_game_over():
                self.show_message(f"\nTurno de {self.game.current_player.name}")
                self.show_board(self.game.current_player)
                x, y = self.ask_coordinates()
                result = self.game.shoot(x, y)
                if result:
                    self.show_message("¡Impacto!")
                    for ship in self.game.opponent.ship_list:
                        if ship.status == ShipStatus.SUNKEN:
                            self.show_message(f"¡Hundiste el {ship.ship_type.name}!")
                else:
                    self.show_message("Agua.")
                if self.game.is_game_over():
                    break
                self.game.switch_turns()

            winner = self.game.get_winner()
            if winner:
                self.show_message(f"\n¡Fin del juego! El ganador es {winner.name}")
        except Exception as e:
            print(f"Ha ocurrido un error inesperado durante el juego: {e}")

if __name__ == "__main__":
    Main().play()