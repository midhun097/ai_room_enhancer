from django.urls import path
from .views import enhance_room

urlpatterns = [
    path('', enhance_room, name="enhance_room"),
]
