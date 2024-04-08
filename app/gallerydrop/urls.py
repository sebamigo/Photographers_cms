from django.urls import path

from . import views

urlpatterns = [
    path("api/droppedimagepage/<pk>/", views.request_DroppedImagePage, name="api_gallerydrop_droppedimagepage_request"),
    path("api/droppedimage/<pk>/", views.request_DroppedImage, name="api_gallerydrop_droppedimage_request"),

    path("viewer/<pk>/", views.DroppedImagePageViewer.as_view(), name="viewer_gallerydrop_DroppedImagePage_view"),
    path("download/<pk>/", views.ImagePackageDownloader.as_view(), name="downloader_gallerydrop_ImagePackage_download")
]