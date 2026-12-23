import unittest
from random import Random

from snake_game import EDGE, Game


class SnakeGameTest(unittest.TestCase):
    def test_waits_for_initial_direction(self):
        game = Game()
        self.assertEqual(game.tick(), "idle")
        self.assertEqual(game.body, [(0, 0)])

    def test_rejects_reversal_even_after_queued_turn(self):
        game = Game()
        game.steer("Right")
        game.tick()
        game.steer("Up")
        game.steer("Left")
        game.tick()
        self.assertEqual(game.body, [(20, 20)])

    def test_eating_grows_snake_and_places_food_off_body(self):
        game = Game(rng=Random(42), food=(20, 0))
        game.steer("Right")
        self.assertEqual(game.tick(), "eat")
        self.assertEqual(game.body, [(20, 0), (0, 0)])
        self.assertEqual((game.score, game.high_score), (10, 10))
        self.assertNotIn(game.food, game.body)

    def test_wall_collision_resets_score_but_keeps_high_score(self):
        game = Game(body=[(EDGE, 0)], score=10, high_score=40)
        game.steer("Right")
        self.assertEqual(game.tick(), "collision")
        self.assertEqual(game.body, [(0, 0)])
        self.assertEqual((game.score, game.high_score), (0, 40))

    def test_body_collision_resets_game(self):
        game = Game(body=[(0, 0), (20, 0), (20, 20), (0, 20)])
        game.steer("Right")
        self.assertEqual(game.tick(), "collision")
        self.assertEqual(game.body, [(0, 0)])

    def test_can_enter_tail_cell_that_moves_away(self):
        game = Game(body=[(0, 0), (0, 20), (20, 20), (20, 0)])
        game.steer("Right")
        self.assertEqual(game.tick(), "move")
        self.assertEqual(game.body[0], (20, 0))
