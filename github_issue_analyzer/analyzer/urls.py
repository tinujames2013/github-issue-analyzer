from django.urls import path
from .views import scan_repo, analyze_repo

urlpatterns = [
    path("scan", scan_repo),
    path("analyze", analyze_repo),
]
