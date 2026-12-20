from rest_framework import serializers


class VoteSerializer(serializers.Serializer):
    twitch_id = serializers.CharField(max_length=100)
    smash_or_pass = serializers.BooleanField()
