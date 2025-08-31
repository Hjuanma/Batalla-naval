# ship.py
from status import Ship_Status, Ship_Type, Ship_Orientation, Ship_Owner

class Ship:
        
    @property
    def ship_type(self):
        """The ship_type property."""
        return self._ship_type
    @ship_type.setter
    def ship_type(self, value):
        self._ship_type = value

    @property
    def orientation(self):
        """The ship orientation property."""
        return self._orientation
    @orientation.setter
    def orientation(self, value):
        self._orientation = value

    @property
    def status(self):
        """The status property."""
        return self._status
    @status.setter
    def status(self, value):
        self._status = value

    @property
    def owner(self):
        """The owner property."""
        return self._owner
    @owner.setter
    def owner(self, value):
        self._owner = value

    @property
    def cell_list(self):
        """The cell_list property."""
        return self._cell_list
    @cell_list.setter
    def cell_list(self, value):
        self._cell_list = value

    @property
    def first_cell(self):
        """The first_cell property."""
        return self.first_cell
    @first_cell.setter
    def first_cell(self, value):
        self.first_cell = value


    def __init__(self, ship_type: Ship_Type, owner: Ship_Owner = Ship_Owner.PLAYER1):
        self.ship_type = ship_type
        self.status = Ship_Status.UNUSED
        self.owner = owner
        self.cell_list = [self.status] * ship_type.value

        


