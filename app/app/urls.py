
from django.contrib import admin
from django.urls import include, path
from django.conf.urls.static import static # Obligatorio para debug e imagenes
from django.conf import settings # Obligatorio para debug e imagenes

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('post.urls'))
]

if settings.DEBUG: # solo cuando estemos en modo DEBUG
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)