# Ludo Game Logic Engine

COLORS = ['red', 'green', 'yellow', 'blue']

START_POSITIONS = {
    'red': 0,
    'green': 13,
    'yellow': 26,
    'blue': 39
}

HOME_ENTRANCE = {
    'red': 50,
    'green': 11,
    'yellow': 24,
    'blue': 37
}

SAFE_POSITIONS = [
    0, 8,
    13, 21,
    26, 34,
    39, 47
]

def initialize_game_state():
    state = {
        'turn': 'red',
        'players': {},
        'dice_value': None,
        'has_rolled': False,
        'winner': None,
        'messages': []
    }

    for color in COLORS:
        state['players'][color] = {
            'tokens': [-1, -1, -1, -1]
        }
    return state

def next_turn(current_turn, active_colors):
    if not active_colors:
        return current_turn
    current_idx = COLORS.index(current_turn)
    for i in range(1, 5):
        next_idx = (current_idx + i) % 4
        next_color = COLORS[next_idx]
        if next_color in active_colors:
            return next_color
    return current_turn

import random

def roll_dice(state):
    if state['has_rolled']:
        return state, False

    value = random.randint(1, 6)
    state['dice_value'] = value
    state['has_rolled'] = True

    color = state['turn']
    if not get_valid_moves(state, color, value):
        state['messages'].append(f"{color} rolled a {value} but has no valid moves.")
        state['turn'] = next_turn(state['turn'], list(state['players'].keys()))
        state['has_rolled'] = False
        state['dice_value'] = None

    return state, True

def get_valid_moves(state, color, dice_value):
    valid_moves = []
    tokens = state['players'][color]['tokens']

    for idx, pos in enumerate(tokens):
        if pos == -1:
            if dice_value == 6:
                valid_moves.append(idx)
        elif pos < 57:
            new_pos, _ = calculate_new_position(color, pos, dice_value)
            if new_pos <= 57:
                valid_moves.append(idx)

    return valid_moves

def move_token(state, color, token_idx):
    if state['turn'] != color or not state['has_rolled']:
        return state, False

    dice_value = state['dice_value']
    valid_moves = get_valid_moves(state, color, dice_value)

    if token_idx not in valid_moves:
        return state, False

    current_pos = state['players'][color]['tokens'][token_idx]
    new_pos, is_main_track = calculate_new_position(color, current_pos, dice_value)

    captured = False
    if is_main_track and new_pos not in SAFE_POSITIONS:
        for opp_color in COLORS:
            if opp_color != color:
                for opp_idx, opp_pos in enumerate(state['players'][opp_color]['tokens']):
                    if opp_pos == new_pos:
                        state['players'][opp_color]['tokens'][opp_idx] = -1
                        state['messages'].append(f"{color} captured {opp_color}'s token!")
                        captured = True

    state['players'][color]['tokens'][token_idx] = new_pos

    if check_win_condition(state, color):
        state['winner'] = color
        state['status'] = 'finished'
        state['messages'].append(f"{color} has won the game!")
        return state, True

    if dice_value == 6 or captured or new_pos == 57:
        state['messages'].append(f"{color} gets another turn!")
        state['has_rolled'] = False
        state['dice_value'] = None
    else:
        state['turn'] = next_turn(state['turn'], list(state['players'].keys()))
        state['has_rolled'] = False
        state['dice_value'] = None

    return state, True

def check_win_condition(state, color):
    tokens = state['players'][color]['tokens']
    return all(pos == 57 for pos in tokens)

def calculate_new_position(color, current_pos, dice_value):
    if current_pos == -1:
        return START_POSITIONS[color], True

    start = START_POSITIONS[color]

    if current_pos >= 52:
        return current_pos + dice_value, False

    distance_traveled = (current_pos - start + 52) % 52
    new_distance = distance_traveled + dice_value

    if new_distance > 50:
        overshoot = new_distance - 50
        return 51 + overshoot, False
    else:
        return (current_pos + dice_value) % 52, True
