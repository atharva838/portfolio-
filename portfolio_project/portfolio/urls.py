from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("projects/", include("projects.urls")),
    path("contact/", include("meetings.urls")),
]

if settings.DEBUG:
    # Serve user-uploaded media (profile picture, resume) in development.
    # In production your host / Nginx / Whitenoise handles this instead.
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
