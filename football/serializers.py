from rest_framework import serializers
from .models import player, club_team


class ClubSerializer(serializers.ModelSerializer):
    class Meta:
        model = club_team
        fields = ['id', 'club_name']


class PlayerSerializer(serializers.ModelSerializer):
    club = ClubSerializer(read_only=True)
    summary = serializers.SerializerMethodField()

    class Meta:
        model = player
        fields = ['id', 'name', 'position', 'nationality', 'club', 'summary']

    def get_summary(self, obj):
        return f"{obj.name} plays at {obj.club}."