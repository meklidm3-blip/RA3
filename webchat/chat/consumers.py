from channels.generic.websocket import AsyncJsonWebsocketConsumer


class ChatConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        self.username = self.scope['session'].get('username')
        raw_room = self.scope['url_route']['kwargs'].get('room_name')
        self.room_name = (raw_room or '').lower()
        if not self.username or not self.room_name:
            await self.close(code=4401)
            return
        self.group_name = f'room_{self.room_name}'
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()
        await self.channel_layer.group_send(
            self.group_name,
            {
                'type': 'chat.system',
                'message': f'{self.username} joined the room.',
            },
        )

    async def disconnect(self, code):
        if hasattr(self, 'group_name'):
            await self.channel_layer.group_discard(self.group_name, self.channel_name)
            await self.channel_layer.group_send(
                self.group_name,
                {
                    'type': 'chat.system',
                    'message': f'{self.username} left the room.',
                },
            )

    async def receive_json(self, content, **kwargs):
        message = (content.get('message') or '').strip()
        if not message:
            return
        safe_message = message[:500]
        await self.channel_layer.group_send(
            self.group_name,
            {
                'type': 'chat.message',
                'message': safe_message,
                'username': self.username,
            },
        )

    async def chat_message(self, event):
        await self.send_json(
            {
                'type': 'chat',
                'message': event['message'],
                'username': event['username'],
            }
        )

    async def chat_system(self, event):
        await self.send_json(
            {
                'type': 'system',
                'message': event['message'],
            }
        )
