from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_protect

from django.core.exceptions import PermissionDenied, BadRequest
from django.http import HttpRequest, HttpResponse
from typing import Optional

from gallerydrop.forms import DroppedImagePageForm
from gallerydrop.models import DroppedImagePage


@csrf_protect
def request_DroppedImagePage(request: HttpRequest, pk: Optional[int] = None) -> HttpResponse:
    if request.method == 'GET':
        checkPermission(request, 'view_droppedimagepage')
        raise BadRequest("Request Method not allowed")
    
    elif request.method == 'POST':
        if pk is None:
            checkPermission(request, 'add_droppedimagepage')
            form = DroppedImagePageForm(request.POST)
            return upsert_DroppedImagePage(request, form)

        else:
            imagePage = get_object_or_404(DroppedImagePage, pk=pk)
            form = DroppedImagePageForm(request.POST, instance=imagePage)

            checkIfUpsertIsAllowed(request, imagePage, form)
            checkIfIsAlreadyEvaluated(imagePage)
            return upsert_DroppedImagePage(request, form)

    elif request.method == 'DELETE':
        checkPermission(request, 'delete_droppedimagepage')
        return delete_DroppedImagePage(request, get_object_or_404(DroppedImagePage, pk=pk))
    else:
        raise BadRequest("Request Method not allowed")

def checkIfUpsertIsAllowed(request: HttpRequest, object: DroppedImagePage, form: DroppedImagePageForm) -> HttpResponse:
    if form.has_protected_fields():
        checkPermission(request, 'change_droppedimagepage')
    else:
        checkKey(request.POST.get('edit_key'), object)
    return True

def checkPermission(request: HttpRequest, required_permission: str) -> bool:
    if not request.user.is_authenticated or not request.user.has_perm(required_permission):
        raise PermissionDenied
    return True

def checkKey(requestKey, imagePage: DroppedImagePage):
    if not requestKey == imagePage.key:
        raise PermissionDenied
    return True

def checkIfIsAlreadyEvaluated(imagePage: DroppedImagePage) -> bool:
    if imagePage.is_evaluated:
        raise BadRequest("Image is already evaluated")
    return True


def upsert_DroppedImagePage(request: HttpRequest, form: DroppedImagePageForm) -> HttpResponse:
    if form.is_valid():
        instance : DroppedImagePage = form.save()
        return HttpResponse(
            status=200,
            content=instance.get_data_as_json(),
            content_type="application/json"
            )
    else:
        raise BadRequest("Invalid Parameters")


def delete_DroppedImagePage(request: HttpRequest, object: DroppedImagePage) -> HttpResponse:
    object.delete()
    return HttpResponse(status=200)

