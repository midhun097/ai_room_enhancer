from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include("core.urls")),
    path('upload/', include("upload.urls")),
    path('classify/', include("classifier.urls")),
    path('enhance/', include("enhancer.urls")),
    path('feedback/', include("feedback.urls")),
    path("about/", views.about, name="about"),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
