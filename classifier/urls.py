from django.urls import path
from .views import classify_room

urlpatterns = [
    path('<int:room_id>/', classify_room, name="classify_room"),
]
