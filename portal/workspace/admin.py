from django.contrib import admin
from .models import Branding

@admin.register(Branding)
class BrandingAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not Branding.objects.exists() and super().has_add_permission(request)
    def has_delete_permission(self, request, obj=None):
        return False
