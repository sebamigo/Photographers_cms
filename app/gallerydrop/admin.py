from django.contrib.auth.mixins import PermissionRequiredMixin
from django.views.generic.edit import UpdateView
from django.contrib import admin
from django.urls import path, reverse
from django.utils.html import format_html
from .models import DroppedImage, DroppedImagePage, ImagePackage, PackedImage


class DroppedImageInline(admin.StackedInline):
    model = DroppedImage
    show_change_link = True
    fieldsets = [
        (None, {"fields": ["title", "description", "image"]}),
    ]
    extra = 1

class DroppedImagePageEditorView(PermissionRequiredMixin, UpdateView):
    permission_required = ['change_droppedimagepage', 'change_droppedimage']
    template_name = "gallerydrop/admin/droppedImagePage_editor.html"
    model = DroppedImagePage
    fields = ["title"]

    def get_success_url(self):
        return reverse("admin:droppedimagepage_editor", args=[self.get_object().pk])

    def get_context_data(self, **kwargs):
        return {
            **super().get_context_data(**kwargs),
            **admin.site.each_context(self.request),
            "opts": self.model._meta,
        }

@admin.register(DroppedImagePage)
class DroppedImagePageAdmin(admin.ModelAdmin):
    list_display = ("title", "is_evaluated", "editor", "public_view")
    inlines = [DroppedImageInline]

    readonly_fields = ["key"]

    def get_urls(self):
        return [
            path(
                "<pk>/editor",
                self.admin_site.admin_view(DroppedImagePageEditorView.as_view()),
                name=f"droppedimagepage_editor",
            ),
            *super().get_urls(),
        ]

    def editor(self, obj: DroppedImagePage) -> str:
        url = reverse("admin:droppedimagepage_editor", args=[obj.pk])
        return format_html(f'<a href="{url}" target="_blank" rel="noopener noreferrer">📝</a>')
    
    def public_view(self, obj: DroppedImagePage) -> str:
        url = reverse("viewer_gallerydrop_DroppedImagePage_view", args=[obj.pk]) + "?k=" + obj.key
        return format_html(f'<a href="{url}" target="_blank" rel="noopener noreferrer">{obj.title}</a>')
    
@admin.register(DroppedImage)
class DroppedImageAdmin(admin.ModelAdmin):
    list_display = ("title", "imagePage")

    readonly_fields = ["rating", "position"]


class DroppedImageInline(admin.StackedInline):
    model = PackedImage
    show_change_link = True
    fieldsets = [
        (None, {"fields": ["image"]}),
    ]
    extra = 1

@admin.register(ImagePackage)
class ImagePackageAdmin(admin.ModelAdmin):
    list_display = ["title", "public_view"]
    inlines = [DroppedImageInline]

    readonly_fields = ["key"]

    def public_view(self, obj: DroppedImagePage) -> str:
        url = reverse("downloader_gallerydrop_ImagePackage_download", args=[obj.pk]) + "?k=" + obj.key
        return format_html(f'<a href="{url}" target="_blank" rel="noopener noreferrer">{obj.title}</a>')