from django.db import models

class RoomImage(models.Model):
    image = models.ImageField(upload_to="rooms/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.id)
