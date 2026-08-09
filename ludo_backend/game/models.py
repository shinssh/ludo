from django.db import models

class GameRoom(models.Model):
    STATUS_CHOICES = [
        ('waiting', 'Waiting for Players'),
        ('playing', 'Playing'),
        ('finished', 'Finished'),
    ]

    room_code = models.CharField(max_length=10, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='waiting')
    current_turn = models.CharField(max_length=10, blank=True, null=True) # red, green, yellow, blue
    board_state = models.JSONField(default=dict)

    def __str__(self):
        return f"Room {self.room_code} - {self.status}"

class Player(models.Model):
    COLOR_CHOICES = [
        ('red', 'Red'),
        ('green', 'Green'),
        ('yellow', 'Yellow'),
        ('blue', 'Blue'),
    ]

    room = models.ForeignKey(GameRoom, related_name='players', on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    color = models.CharField(max_length=10, choices=COLOR_CHOICES)
    is_connected = models.BooleanField(default=True)
    channel_name = models.CharField(max_length=255, blank=True, null=True) # Store channel for targeted messages

    def __str__(self):
        return f"{self.name} ({self.color}) in {self.room.room_code}"
