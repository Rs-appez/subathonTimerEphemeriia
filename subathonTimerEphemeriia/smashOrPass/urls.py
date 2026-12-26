from django.urls import include, path
from rest_framework.routers import DefaultRouter

from smashOrPass.views_api import VoteViewSet

from . import views

router = DefaultRouter()
router.register(r"vote", VoteViewSet, basename="vote")

urlpatterns = [
    path("api/", include(router.urls)),
    path("", views.start, name="smash_or_pass_start"),
    path("play/", views.smash_or_pass, name="smash_or_pass"),
    path("next/", views.next_suggestion, name="smash_or_pass_next"),
    path("vote/<int:pk>/", views.vote, name="smash_or_pass_vote"),
    path("result/<int:pk>/", views.result, name="smash_or_pass_result"),
]
