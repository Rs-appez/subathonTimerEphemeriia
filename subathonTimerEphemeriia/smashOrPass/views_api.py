from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response

from .models import Suggestion, User, Vote
from .serializers import VoteSerializer


class VoteViewSet(viewsets.ViewSet):
    permission_classes = [IsAdminUser]
    queryset = Vote.objects.all()
    serializer_class = VoteSerializer

    @action(detail=False, methods=["post"], url_path="vote")
    def create_vote(self, request):
        suggestion = Suggestion.objects.filter(active=True).first()
        if not suggestion:
            return Response(
                {"error": "No active suggestion"}, status=status.HTTP_400_BAD_REQUEST
            )
        user, _ = User.objects.get_or_create(twitch_id=request.data.get("twitch_id"))
        username = request.data.get("twitch_name")

        _, updated = Vote.objects.update_or_create(
            user=user,
            suggestion=suggestion,
            defaults={"smash_or_pass": request.data.get("smash_or_pass")},
        )

        return Response(
            {"message": "Vote created" if not updated else "Vote updated"},
            status=status.HTTP_201_CREATED,
        )
