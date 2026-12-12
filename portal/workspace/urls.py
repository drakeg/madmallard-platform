from django.contrib import admin
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.urls import path
from .models import Branding

@login_required
def home(request):
    brand = Branding.objects.order_by("pk").first() or Branding()
    return render(request, "workspace/home.html", {"brand": brand})

urlpatterns = [path("", home), path("admin/", admin.site.urls)]
