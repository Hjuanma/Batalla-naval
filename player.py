from status import Ship_Status, Ship_Type, Ship_Orientation, Ship_Owner, Cell_Status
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

    def __init__(self, name: str, player: Ship_Owner):
        """
        Inicializa el jugador con su nombre y tipo.
        Crea la lista de barcos iniciales.
        """
        self.name = name
        self.player = player
        self._ship_list = [Ship(ship_type= Ship_Type.ACORAZADO),
                           Ship(ship_type= Ship_Type.SUBMARINO),
                           Ship(ship_type= Ship_Type.DESTRUCTOR)]
        
    def place_ship(self, ship: Ship_Type, position_x: int, position_y: int, orientation: Ship_Orientation):
        """
        Coloca un barco en el tablero en la posición y orientación indicadas.
        Verifica que la posición sea válida y actualiza el estado del barco.
        """
        for ship_item in self.ship_list:
            # Verifica que el barco esté disponible para colocar
            if not ship_item.ship_type == ship and  not ship_item.status == Ship_Status.UNUSED:
                return False
            
            # Verifica que el barco no se salga del tablero (horizontal)
            if orientation == Ship_Orientation.HORIZONTAL and position_x + ship_item.ship_type.value > 9:
                return False
            
            # Verifica que el barco no se salga del tablero (vertical)
            if orientation == Ship_Orientation.VERTICAL and position_y + ship_item.ship_type.value > 9:
                return False
                
            ship_item.status = Ship_Status.ONBOARD
            ship_item.orientation = orientation

            # Asigna el estado de la celda según el tipo de barco
            match ship:
                case Ship_Type.ACORAZADO:
                    cell_type = Cell_Status.ACORAZADO
                case Ship_Type.SUBMARINO:
                    cell_type = Cell_Status.SUBMARINO
                case Ship_Type.DESTRUCTOR:
                    cell_type = Cell_Status.DESTRUCTOR
            # Crea la lista de celdas ocupadas por el barco
            ship_item.cell_list = [Board_Cell(position_x + i if orientation == Ship_Orientation.HORIZONTAL else position_x,
                                              position_y if orientation == Ship_Orientation.HORIZONTAL else position_y + i,
                                              cell_type) for i in range(ship.value)]
            return True
        return False
        
    def all_ships_sunken(self) -> bool:
        """
        Verifica si todos los barcos del jugador han sido hundidos.
        """
        return not any(map(lambda ship: ship.status != Ship_Status.SUNKEN, self.ship_list))
    
    def check_shot(self, position_x: int, position_y: int) -> bool:
        """
        Verifica si un disparo ha impactado algún barco en la posición dada.
        Actualiza el estado de la celda y del barco si es necesario.
        """
        for ship in self.ship_list:
            if ship.status == Ship_Status.ONBOARD:
                for cell in ship.cell_list:
                    if cell.position_x == position_x and cell.position_y == position_y:
                        cell.status = Cell_Status.HIT
                        # Si todas las celdas del barco están impactadas, el barco se hunde
                        if all(map(lambda c: c.status == Cell_Status.HIT, ship.cell_list)):
                            ship.status = Ship_Status.SUNKEN
                        return True
        return False