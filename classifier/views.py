from django.shortcuts import render, redirect
from upload.models import RoomImage

def classify_room(request, room_id):
    room = RoomImage.objects.get(id=room_id)

    # Dummy classifier → replace with real model later
    predicted_type = "living room"

    request.session['room_type'] = predicted_type
    request.session['room_image'] = room.image.url

    return redirect("enhance_room")
