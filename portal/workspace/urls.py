from django.contrib import admin
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.urls import path
from django.http import JsonResponse
from django.db import connection
from .models import Branding

@login_required
def home(request):
    brand = Branding.objects.order_by("pk").first() or Branding()
    return render(request, "workspace/home.html", {"brand": brand})

def healthz(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
    return JsonResponse({"status": "ok"})

urlpatterns = [path("healthz/", healthz), path("", home), path("admin/", admin.site.urls)]
