import json
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async
from .models import GameRoom, Player
from .game_logic import initialize_game_state, roll_dice, move_token

class GameConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_code = self.scope['url_route']['kwargs']['room_code']
        self.room_group_name = f'game_{self.room_code}'

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        data = json.loads(text_data)
        action = data.get('action')
        color = data.get('color')

        if action == 'join':
            name = data.get('name')
            await self.handle_join(name, color)

        elif action == 'roll_dice':
            await self.handle_roll_dice(color)

        elif action == 'move_token':
            token_idx = data.get('token_idx')
            await self.handle_move_token(color, token_idx)

    async def handle_join(self, name, color):
        room, created = await sync_to_async(GameRoom.objects.get_or_create)(room_code=self.room_code)

        if created or not room.board_state:
            room.board_state = initialize_game_state()
            room.current_turn = 'red'
            await sync_to_async(room.save)()

        player, _ = await sync_to_async(Player.objects.get_or_create)(
            room=room, color=color, defaults={'name': name, 'channel_name': self.channel_name}
        )

        if color not in room.board_state['players'] or not room.board_state['players'][color].get('active'):
           room.board_state['players'][color]['active'] = True
           await sync_to_async(room.save)()

        await self.broadcast_state(room)

    async def handle_roll_dice(self, color):
        room = await sync_to_async(GameRoom.objects.get)(room_code=self.room_code)
        state = room.board_state

        new_state, success = roll_dice(state)
        if success:
            room.board_state = new_state
            room.current_turn = new_state['turn']
            await sync_to_async(room.save)()
            await self.broadcast_state(room)

    async def handle_move_token(self, color, token_idx):
        room = await sync_to_async(GameRoom.objects.get)(room_code=self.room_code)
        state = room.board_state

        new_state, success = move_token(state, color, token_idx)
        if success:
            room.board_state = new_state
            room.current_turn = new_state['turn']
            await sync_to_async(room.save)()
            await self.broadcast_state(room)

    async def broadcast_state(self, room):
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'game_state_update',
                'state': room.board_state,
                'room_code': room.room_code,
            }
        )

    async def game_state_update(self, event):
        await self.send(text_data=json.dumps({
            'state': event['state'],
            'room_code': event['room_code']
        }))
