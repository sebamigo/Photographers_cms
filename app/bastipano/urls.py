from django.urls import path

from . import views

urlpatterns = [
    path("api/panoramahotspotmodels/", views.request_PanoramaHotSpotModel, name="api_bastipano_panoramahotspotmodel_add"),
    path("api/panoramahotspotmodels/<pk>/", views.request_PanoramaHotSpotModel, name="api_bastipano_panoramahotspotmodel_change"),

    path("api/panoramaroommodels/<pk>/northoffset", views.updateNorthOffset_PanoramaRoomModel, name="api_bastipano_panoramaroommodel_change_northoffset"),
    path("api/panoramaroommodels/<pk>/startpoint", views.updateStartPoint_PanoramaRoomModel, name="api_bastipano_panoramaroommodel_change_start"),

    path("viewer/panoramas/<pk>/", views.view_Panorama, name="viewer_bastipano_panoramamodel_view"),
]