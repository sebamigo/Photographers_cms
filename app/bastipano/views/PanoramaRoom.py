from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_protect
from bastipano.forms.PanoramaHotSpot import PanoramaHotSpotEditForm

from bastipano.models.Panorama import PanoramaHotSpotModel, PanoramaRoomModel
from django.core.exceptions import PermissionDenied, BadRequest
from django.http import HttpRequest, HttpResponse
from typing import Optional

@csrf_protect
def updateNorthOffset_PanoramaRoomModel(request: HttpRequest, pk: Optional[int] = None) -> HttpResponse:
    if request.method == 'GET':
        checkPermission(request, 'view_panoramaroommodel')
        raise BadRequest("Request Method not allowed")
    
    elif request.method == 'POST':
        if pk is None:
            checkPermission(request, 'add_panoramaroommodel')
            raise BadRequest("Request Method not allowed")

        else:
            checkPermission(request, 'change_panoramaroommodel')
            return updateNorthOffset(request, get_object_or_404(PanoramaRoomModel, pk=pk))

    elif request.method == 'DELETE':
        checkPermission(request, 'delete_panoramahotspotmodel')
        raise BadRequest("Request Method not allowed")
    else:
        raise BadRequest("Request Method not allowed")


@csrf_protect
def updateStartPoint_PanoramaRoomModel(request: HttpRequest, pk: Optional[int] = None) -> HttpResponse:
    if request.method == 'GET':
        checkPermission(request, 'view_panoramaroommodel')
        raise BadRequest("Request Method not allowed")
    
    elif request.method == 'POST':
        if pk is None:
            checkPermission(request, 'add_panoramaroommodel')
            raise BadRequest("Request Method not allowed")

        else:
            checkPermission(request, 'change_panoramaroommodel')
            return updateStartPoint(request, get_object_or_404(PanoramaRoomModel, pk=pk))

    elif request.method == 'DELETE':
        checkPermission(request, 'delete_panoramahotspotmodel')
        raise BadRequest("Request Method not allowed")
    else:
        raise BadRequest("Request Method not allowed")


def checkPermission(request: HttpRequest, required_permission: str) -> bool:
    if not request.user.is_authenticated or not request.user.has_perm(required_permission):
        raise PermissionDenied
    return True


def updateNorthOffset(request: HttpRequest, object: PanoramaRoomModel) -> HttpResponse:
    northOffset = request.POST.get('north_offset')
    if northOffset is not None:
        object.northOffset = northOffset
        object.save()
        return HttpResponse(
            status=200,
            content=object.get_data_as_json(),
            content_type="application/json"
            )
    else:
        raise BadRequest("Invalid Parameters")

def updateStartPoint(request: HttpRequest, object: PanoramaRoomModel) -> HttpResponse:
    pitch = request.POST.get('pitch')
    yaw = request.POST.get('yaw')
    if pitch is not None and yaw is not None:
        object.pitch = pitch
        object.yaw = yaw
        object.save()
        return HttpResponse(
            status=200,
            content=object.get_data_as_json(),
            content_type="application/json"
            )
    else:
        raise BadRequest("Invalid Parameters")