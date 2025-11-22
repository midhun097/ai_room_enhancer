from django.db import models

class Feedback(models.Model):
    enhanced_image = models.ImageField(upload_to="feedback/")
    liked = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
