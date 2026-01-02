from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # auth login/logout
    path('accounts/', include('django.contrib.auth.urls')),

    # ckeditor uploader
    path('ckeditor/', include('ckeditor_uploader.urls')),

    # apps
    path('', include('prodi.urls')),
    path('berita/', include('news.urls')),
    
    path('ckeditor/', include('ckeditor_uploader.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
