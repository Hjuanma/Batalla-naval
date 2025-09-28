import unittest
from player import Player
from board import Board
from ship import Ship
from game import Game
from status import ShipOwner, ShipType, ShipOrientation, ShipStatus, CellStatus

class TestPlayer(unittest.TestCase):
    def setUp(self):
        self.player = Player("Juan", ShipOwner.PLAYER1)

    def test_player_creation(self):
        self.assertEqual(self.player.name, "Juan")
        self.assertEqual(self.player.player, ShipOwner.PLAYER1)
        self.assertEqual(len(self.player.ship_list), 3)

    def test_place_ship_valid(self):
        result = self.player.place_ship(ShipType.ACORAZADO, 0, 0, ShipOrientation.HORIZONTAL)
        self.assertTrue(result)
        self.assertEqual(self.player.ship_list[0].status, ShipStatus.ONBOARD)

    def test_place_ship_invalid_overlap(self):
        self.player.place_ship(ShipType.ACORAZADO, 0, 0, ShipOrientation.HORIZONTAL)
        result = self.player.place_ship(ShipType.SUBMARINO, 0, 0, ShipOrientation.HORIZONTAL)
        self.assertFalse(result)

    def test_all_ships_placed(self):
        for ship in self.player.ship_list:
            self.player.place_ship(ship.ship_type, 0, ship.ship_type.value, ShipOrientation.HORIZONTAL)
        self.assertTrue(self.player.all_ships_placed())

class TestBoard(unittest.TestCase):
    def setUp(self):
        self.board = Board()

    def test_board_initialization(self):
        self.assertEqual(len(self.board._board), 10)
        self.assertEqual(len(self.board._board[0]), 10)

    def test_get_cell(self):
        cell = self.board.get_cell(0, 0)
        self.assertEqual(cell.position_x, 0)
        self.assertEqual(cell.position_y, 0)
        self.assertEqual(cell.status, CellStatus.EMPTY)

    def test_set_cell_status(self):
        self.board.set_cell_status(1, 1, CellStatus.HIT)
        cell = self.board.get_cell(1, 1)
        self.assertEqual(cell.status, CellStatus.HIT)

class TestShip(unittest.TestCase):
    def test_ship_creation(self):
        ship = Ship(ShipType.ACORAZADO)
        self.assertEqual(ship.ship_type, ShipType.ACORAZADO)
        self.assertEqual(ship.status, ShipStatus.UNUSED)

class TestGame(unittest.TestCase):
    def setUp(self):
        self.player1 = Player("Ana", ShipOwner.PLAYER1)
        self.player2 = Player("Luis", ShipOwner.PLAYER2)
        self.game = Game(self.player1, self.player2)

    def test_switch_turns(self):
        current = self.game.current_player
        self.game.switch_turns()
        self.assertNotEqual(self.game.current_player, current)

    def test_shoot_and_sink(self):
        self.player2.place_ship(ShipType.ACORAZADO, 0, 0, ShipOrientation.HORIZONTAL)
        for i in range(4):
            self.game.shoot(i, 0)
        sunk = self.player2.ship_list[0].status
        self.assertEqual(sunk, ShipStatus.SUNKEN)

    def test_is_game_over(self):
        self.player2.place_ship(ShipType.ACORAZADO, 0, 0, ShipOrientation.HORIZONTAL)
        for i in range(4):
            self.game.shoot(i, 0)
        self.assertTrue(self.game.is_game_over())

    def test_get_winner(self):
        self.player2.place_ship(ShipType.ACORAZADO, 0, 0, ShipOrientation.HORIZONTAL)
        for i in range(4):
            self.game.shoot(i, 0)
        winner = self.game.get_winner()
        self.assertEqual(winner, self.player1)

if __name__ == "__main__":
    unittest.main()
