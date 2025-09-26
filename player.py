from board import Board
from status import ShipStatus, ShipType, ShipOrientation, ShipOwner, CellStatus
from ship import Ship
from board_cell import Board_Cell

class Player:
    """
    Clase que representa a un jugador en el juego de Batalla Naval.
    Gestiona el nombre, los barcos y las acciones del jugador.
    """

    @property
    def name(self) -> str:
        """Propiedad para obtener el nombre del jugador."""
        return self._name

    @name.setter
    def name(self, value):
        """Propiedad para establecer el nombre del jugador."""
        self._name = value

    @property
    def ship_list(self):
        """Propiedad para obtener la lista de barcos del jugador."""
        return self._ship_list
    
    @property
    def player(self):
        """Propiedad para obtener el tipo de jugador (dueño del barco)."""
        return self._player

    @player.setter
    def player(self, value):
        """Propiedad para establecer el tipo de jugador."""
        self._player = value

    @property
    def board(self) -> Board:
        """Propiedad para obtener el tablero del juego."""
        return self._board
    
    @board.setter
    def board(self, value):
        """Propiedad para establecer el tablero del juego."""
        self._board = value

    def __init__(self, name: str, player: ShipOwner):
        """
        Inicializa el jugador con su nombre y tipo.
        Crea la lista de barcos iniciales.
        """
        self.name = name
        self.player = player
        self._ship_list = [Ship(ship_type= ShipType.ACORAZADO),
                           Ship(ship_type= ShipType.SUBMARINO),
                           Ship(ship_type= ShipType.DESTRUCTOR)]
        self.board = Board()
        
    def reset_ships(self):
        """
        Reinicia el estado de todos los barcos del jugador a UNUSED.
        """
        for ship in self.ship_list:
            ship.status = ShipStatus.UNUSED
            for cell in ship.cell_list:
                cell.status = CellStatus.EMPTY

    def all_ships_placed(self) -> bool:
        """
        Verifica si todos los barcos del jugador han sido colocados en el tablero.
        """
        return not any(map(lambda ship: ship.status == ShipStatus.UNUSED, self.ship_list))
        
    
    def all_ships_sunken(self) -> bool:
        """
        Verifica si todos los barcos del jugador han sido hundidos.
        """
        return not any(map(lambda ship: ship.status != ShipStatus.SUNKEN, self.ship_list))
    
    def place_ship(self, ship, position_x: int, position_y: int, orientation: ShipOrientation) -> bool:
        """
        Coloca un barco en el tablero en la posición y orientación indicadas.
        Verifica que la posición sea válida y actualiza el estado del barco.
        """
        for ship_item in self.ship_list:
            # Verifica que el barco esté disponible para colocar
            if not ship_item.ship_type == ship or ship_item.status != ShipStatus.UNUSED:
                continue
            
            # Verifica que el barco no se salga del tablero (horizontal)
            if orientation == ShipOrientation.HORIZONTAL and position_x + ship_item.ship_type.value > 10:
                return False
            
            # Verifica que el barco no se salga del tablero (vertical)
            if orientation == ShipOrientation.VERTICAL and position_y + ship_item.ship_type.value > 10:
                return False
            
            # Verifica que las celdas estén libres para colocar el barco
            if orientation == ShipOrientation.HORIZONTAL:
                for x in range(position_x, position_x + ship_item.ship_type.value):
                    if self.board.get_cell(x, position_y).status != CellStatus.EMPTY:
                        return False
            else:  # VERTICAL
                for y in range(position_y, position_y + ship_item.ship_type.value):
                    if self.board.get_cell(position_x, y).status != CellStatus.EMPTY:
                        return False
            
            # Coloca el barco en las celdas correspondientes
            ship_item.cell_list = []
            if orientation == ShipOrientation.HORIZONTAL:
                for x in range(position_x, position_x + ship_item.ship_type.value):
                    self.board.set_cell_status(x, position_y, CellStatus(ship_item.ship_type.value))
                    ship_item.cell_list.append(self.board.get_cell(x, position_y))
            else:  # VERTICAL
                for y in range(position_y, position_y + ship_item.ship_type.value):
                    self.board.set_cell_status(position_x, y, CellStatus(ship_item.ship_type.value))
                    ship_item.cell_list.append(self.board.get_cell(position_x, y))
            
            # Actualiza el estado del barco a 'ONBOARD'
            ship_item.status = ShipStatus.ONBOARD
            return True
        
        return False
