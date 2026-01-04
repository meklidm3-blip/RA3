from django.db import models
from django.core.validators import RegexValidator

safe_room_name = RegexValidator(
    regex=r'^[\w-]+$',
    message='Use letters, numbers, underscores, or hyphens only.',
)


class Environment(models.Model):
    name = models.CharField(
        max_length=50,
        unique=True,
        db_index=True,
        validators=[safe_room_name],
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
