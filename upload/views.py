from django.shortcuts import render, redirect
from .models import RoomImage

def upload_image(request):
    if request.method == "POST":
        img = request.FILES.get("room_image")
        room = RoomImage.objects.create(image=img)
        return redirect("classify_room", room_id=room.id)
    return render(request, "upload.html")
