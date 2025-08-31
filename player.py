from status import Ship_Status, Ship_Type, Ship_Orientation, Ship_Owner, Cell_Status
from ship import Ship
from board_cell import Board_Cell

class Player:

    @property
    def name(self) -> str:
        """The name property."""
        return self._name
    @name.setter
    def name(self, value):
        self._name = value

    @property
    def ship_list(self):
        """The ship_list property."""
        return self._ship_list
    
    @property
    def player(self):
        """The player property."""
        return self._player
    @player.setter
    def player(self, value):
        self._player = value



    def __init__(self, name: str, player: Ship_Owner):
        self.name = name
        self.player = player
        self._ship_list = [Ship(ship_type= Ship_Type.ACORAZADO, owner=self.player),
                           Ship(ship_type= Ship_Type.SUBMARINO, owner=self.player),
                           Ship(ship_type= Ship_Type.DESTRUCTOR, owner=self.player)]
        
    def place_ship(self, ship: Ship_Type, position_x: int, position_y: int, orientation: Ship_Orientation):
        for ship_item in self.ship_list:
            if not ship_item.ship_type == ship and  not ship_item.status == Ship_Status.UNUSED:
                return False
            
            if orientation == Ship_Orientation.HORIZONTAL and position_x + ship_item.ship_type.value > 9:
                return False
            
            if orientation == Ship_Orientation.VERTICAL and position_y + ship_item.ship_type.value > 9:
                return False
                
            ship_item.status = Ship_Status.ONBOARD
            ship_item.orientation = orientation
            cell = Board_Cell(position_x, position_y)

            match ship:
                case Ship_Type.ACORAZADO:
                    cell.status = Cell_Status.ACORAZADO
                case Ship_Type.SUBMARINO:
                    cell.status = Cell_Status.SUBMARINO
                case Ship_Type.DESTRUCTOR:
                    cell.status = Cell_Status.DESTRUCTOR

            ship_item.first_cell = cell
            ship_item.cell_list = [Board_Cell(position_x + i if orientation == Ship_Orientation.HORIZONTAL else position_x,
                                                position_y if orientation == Ship_Orientation.HORIZONTAL else position_y + i,
                                                cell.status) for i in range(ship.value)]
            return True
        return False
        
    def all_ships_sunken(self) -> bool:
        return not any(map(lambda ship: ship.status != Ship_Status.SUNKEN, self.ship_list))
    
    def check_shot(self, position_x: int, position_y: int) -> bool:
        for ship in self.ship_list:
            if ship.status == Ship_Status.ONBOARD:

                for cell in ship.cell_list:
                    if cell.position_x == position_x and cell.position_y == position_y:
                        cell.status = Cell_Status.HIT
                        if all(map(lambda c: c.status == Cell_Status.HIT, ship.cell_list)):
                            ship.status = Ship_Status.SUNKEN
                        return True
        return False