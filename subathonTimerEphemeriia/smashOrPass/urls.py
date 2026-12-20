from django.urls import include, path
from rest_framework.routers import DefaultRouter

from smashOrPass.views_api import VoteViewSet

router = DefaultRouter()
router.register(r"vote", VoteViewSet, basename="vote")

urlpatterns = [
    path("api/", include(router.urls)),
]
