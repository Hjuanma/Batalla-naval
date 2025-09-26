from player import Player
from status import CellStatus, ShipStatus

class Game:
    """
    Clase principal que gestiona la lógica del juego Batalla Naval.
    Controla los jugadores, el tablero, los turnos y las acciones principales.
    """

    @property
    def player1(self) -> Player:
        """Propiedad para obtener el jugador 1."""
        return self._player1
    @player1.setter
    def player1(self, value:Player):
        """Propiedad para establecer el jugador 1."""
        self._player1 = value

    @property
    def player2(self) -> Player:
        """Propiedad para obtener el jugador 2."""
        return self._player2
    @player2.setter
    def player2(self, value:Player):
        """Propiedad para establecer el jugador 2."""
        self._player2 = value

    @property
    def current_player(self) -> Player:
        """Propiedad para obtener el jugador actual (quien tiene el turno)."""
        return self._current_player
    @current_player.setter
    def current_player(self, value:Player):
        """Propiedad para establecer el jugador actual."""
        self._current_player = value

    @property
    def opponent(self) -> Player:
        """Propiedad para obtener el oponente del jugador actual."""
        return self._opponent
    @opponent.setter
    def opponent(self, value:Player):
        """Propiedad para establecer el oponente."""
        self._opponent = value

    
    def __init__(self, player1, player2):
        """
        Inicializa el juego con dos jugadores y asigna el turno inicial.
        """
        self.player1 = player1
        self.player2 = player2
        self.current_player = player1
        self.opponent = player2

    def switch_turns(self):
        """
        Cambia el turno entre los jugadores.
        """
        self.current_player, self.opponent = self.opponent, self.current_player

    def check_winner(self):
        """
        Verifica si el jugador actual ha ganado (si el oponente no tiene barcos activos).
        """
        if self.opponent.all_ships_sunken():
            return self.current_player
        return None
    
    def check_shot(self, player: Player, position_x: int, position_y: int) -> bool:
        """
        Verifica si un disparo ha impactado algún barco en la posición dada.
        Actualiza el estado de la celda y del barco si es necesario.
        """
        for ship in player.ship_list:
            if ship.status == ShipStatus.ONBOARD:
                for cell in ship.cell_list:
                    if cell.position_x == position_x and cell.position_y == position_y:
                        cell.status = CellStatus.HIT
                        # Si todas las celdas del barco están impactadas, el barco se hunde
                        if all(map(lambda c: c.status == CellStatus.HIT, ship.cell_list)):
                            ship.status = ShipStatus.SUNKEN
                        return True
        return False
    
    def shoot(self, position_x: int, position_y: int) -> bool:
        """
        Realiza un disparo en la posición dada.
        Actualiza el estado de la celda y cambia el turno si es un fallo.
        Devuelve True si es un impacto, False si es un fallo.
        """
        opponent_cell = self.opponent.board.get_cell(position_x, position_y)
        player_cell = self.current_player.board.get_cell(position_x, position_y)

        if opponent_cell.status in [CellStatus.HIT, CellStatus.MISS]:
            # La celda ya ha sido disparada antes
            return False
        
        if self.check_shot(self.opponent, position_x, position_y):
            # Impacto
            player_cell.status = opponent_cell.status = CellStatus.HIT
            return True
        else:
            # Fallo
            player_cell.status = CellStatus.MISS
            return False
        
    def reset(self):
        """
        Reinicia el juego, incluyendo el tablero y los barcos de ambos jugadores.
        """
        self.player1.board.reset()
        self.player2.board.reset()
        self.player1.reset_ships()
        self.player2.reset_ships()
        self.current_player = self.player1
        self.opponent = self.player2

    def place_ship(self, ship, position_x: int, position_y: int, orientation) -> bool:
        """
        Coloca un barco en el tablero del jugador actual.
        Devuelve True si el barco se colocó correctamente, False en caso contrario.
        """
        return self.current_player.place_ship(ship, position_x, position_y, orientation)
    
    def all_ships_placed(self) -> bool:
        """
        Verifica si el jugador actual ha colocado todos sus barcos.
        """
        return self.current_player.all_ships_placed()
    
    def get_winner(self):
        """
        Devuelve el jugador ganador si hay uno, None en caso contrario.
        """
        return self.check_winner()

    def is_game_over(self) -> bool:
        """
        Verifica si el juego ha terminado.
        """
        return self.check_winner() is not None