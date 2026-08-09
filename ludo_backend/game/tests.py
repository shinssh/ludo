from django.test import TestCase
from .game_logic import initialize_game_state, roll_dice, move_token, calculate_new_position

class GameLogicTests(TestCase):
    def test_initialize_state(self):
        state = initialize_game_state()
        self.assertEqual(state['turn'], 'red')
        self.assertFalse(state['has_rolled'])
        for color in ['red', 'green', 'yellow', 'blue']:
            self.assertEqual(state['players'][color]['tokens'], [-1, -1, -1, -1])

    def test_calculate_new_position(self):
        pos, is_main = calculate_new_position('red', -1, 6)
        self.assertEqual(pos, 0)
        self.assertTrue(is_main)

        pos, is_main = calculate_new_position('red', 5, 4)
        self.assertEqual(pos, 9)
        self.assertTrue(is_main)

        pos, is_main = calculate_new_position('red', 49, 4)
        self.assertEqual(pos, 54)
        self.assertFalse(is_main)

    def test_move_token_out_of_base(self):
        state = initialize_game_state()
        state['dice_value'] = 6
        state['has_rolled'] = True

        new_state, success = move_token(state, 'red', 0)
        self.assertTrue(success)
        self.assertEqual(new_state['players']['red']['tokens'][0], 0)
        self.assertFalse(new_state['has_rolled'])
        self.assertEqual(new_state['turn'], 'red')
