from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('core/', include('core.urls')),  # todas tus URLs de core quedan igual
    path('', RedirectView.as_view(url='/core/', permanent=False)),  # redirige "/" a "/core/"
]

#para visualizar imagen 
from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
